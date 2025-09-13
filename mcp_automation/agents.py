import os
import asyncio
import pytz
from datetime import date, datetime
from playwright.async_api import async_playwright

from db.db_utils import get_session
from db.models import LoginInfo, ApplicationFormData, Status
from mcp_automation.utils import save_user_json, is_user_registered, get_country_value, get_aus_time, make_password, get_password_for_email
from mcp_automation.schemas import COURSE_SCHEMA_MAP, STEP_FIELD_MAPPINGS
from agents.comms_agent import run_autofill_email_agent


async def register_user(session, user_json, password):
    user = LoginInfo(
        email=user_json["student_email"],
        firstname=user_json["student_first_name"],
        lastname=user_json["student_last_name"],
        password=password,
        registered_at=get_aus_time(),
    )
    session.merge(user)
    session.commit()
    save_user_json(user_json)

async def log_application_submission(session, email, course_applied, app_data, files):
    app = ApplicationFormData(
        email=email,
        course_applied=course_applied,
        application_data=app_data,
        files=files,
        submitted_at=get_aus_time(),
    )
    session.add(app)
    session.commit()

    today = date.today()
    status = session.query(Status).get(today)
    if status:
        status.submission_count += 1
    else:
        status = Status(submission_date=today, submission_count=1)
        session.add(status)
    session.commit()

async def fill_registration(page, user_json):
    password = make_password(user_json["student_first_name"])
    print("Filling registration form...")
    await page.fill('input[name="first_name"]', user_json["student_first_name"])
    await page.fill('input[name="last_name"]', user_json["student_last_name"])
    await page.fill('input[name="email"]', user_json["student_email"])
    await page.fill('input[name="password1"]', password)
    await page.fill('input[name="password2"]', password)

    role_map = {"Agent": "2", "Student": "3", "Alumni": "4"}
    user_type = user_json.get("user_type", "Student")
    role_value = role_map.get(user_type, "3")
    await page.select_option('select[name="role"]', role_value)

    if role_value == "2":
        org = user_json.get("organisation_name", "Test Org")
        await page.fill('input[name="organisation_name"]', org)
        print(f"Filling org: {org}")

    await page.screenshot(path="registration_debug.png")
    await page.click('button[type="submit"]')
    await asyncio.sleep(3)

    errors = await page.locator(".invalid-feedback, .alert-danger, .text-danger").all_inner_texts()
    errors_clean = [e.strip().lower() for e in errors if e and e.strip()]
    if errors_clean:
        if any("email" in e and ("use" in e or "already" in e) for e in errors_clean):
            print("Email already in use or already registered. Skipping to login.")
            await page.screenshot(path="registration_failed.png")
            return "already_registered"
        else:
            print("Registration error(s) found:", errors_clean)
            await page.screenshot(path="registration_failed.png")
            raise Exception(f"Registration failed: {errors_clean}")
    print("Registration submitted.")
    return "registered"

async def login(page, email, password):
    await page.fill('input[name="username"]', email)
    await page.fill('input[name="password"]', password)
    await page.click('button[type="submit"]')
    await page.wait_for_url("**/applicant/")

async def select_course(page, course_name):
    await page.wait_for_selector(".card a")
    anchors = await page.query_selector_all(".card a")
    found = False
    for anchor in anchors:
        text = await anchor.inner_text()
        clean_text = " ".join(text.replace('\n', ' ').split())
        if course_name.strip().lower() in clean_text.lower():
            print(f"Clicking course: {clean_text}")
            await anchor.click()
            await page.wait_for_load_state("networkidle")
            found = True
            break
    if not found:
        raise Exception(f"Course '{course_name}' not found on courses page.")
    print("Course selected, navigated to:", page.url)
    return page.url

def field_dependency_met(field_def, user_json):
    depends = field_def.get("depends_on")
    if not depends:
        return True
    for dep_key, dep_val in depends.items():
        if str(user_json.get(dep_key, "")).lower() != str(dep_val).lower():
            return False
    return True

async def fill_application(page, user_json):
    course = user_json.get("course")
    if course not in COURSE_SCHEMA_MAP or course not in STEP_FIELD_MAPPINGS:
        raise Exception(f"No schema or step mapping for course: {course}")

    schema = COURSE_SCHEMA_MAP[course]
    step_fields = STEP_FIELD_MAPPINGS[course]
    schema_fields = {field["name"]: field for field in schema}
    all_form_data = {}
    uploaded_files = []

    for step_idx, fields_in_step in enumerate(step_fields):
        print(f"Filling application step {step_idx+1}: {page.url}")
        step_data = {}

        for field in fields_in_step:
            field_def = schema_fields.get(field)
            if not field_def:
                print(f"Field {field} not defined in schema, skipping.")
                continue

            if not field_dependency_met(field_def, user_json):
                print(f"Field '{field}' skipped due to unmet dependency {field_def.get('depends_on')}")
                continue

            is_file = field_def["type"] == "file"
            value = user_json.get(field)

            if is_file:
                filename = value if value else "blank.pdf"
                filepath = filename if os.path.isabs(filename) else os.path.abspath(filename)
                try:
                    await page.set_input_files(f'input[name="{field}"]', filepath)
                    uploaded_files.append({"field": field, "file": os.path.basename(filepath)})
                    step_data[field] = os.path.basename(filepath)
                    print(f"File input for '{field}': {filepath}")
                except Exception as e:
                    print(f"Skipping file field '{field}' due to error: {e}")
                continue

            if value is None or value == "":
                print(f"Field '{field}' not in user JSON or is empty, skipping.")
                continue

            try:
                if field_def["type"] == "date":
                    await page.fill(f'input[name="{field}"]', value)
                    step_data[field] = value
                elif field_def["type"] == "select-one":
                    if field in [
                        "country",
                        "country_of_citizenship",
                        "address_country",
                        "qual_country_1",
                        "qual_country_2"
                    ]:
                        country_val = get_country_value(value)
                        if country_val:
                            await page.select_option(f'select[name="{field}"]', country_val)
                            step_data[field] = country_val
                        else:
                            print(f"Country value not found for: {value} (field: {field})")
                            continue
                    else:
                        await page.select_option(f'select[name="{field}"]', value)
                        step_data[field] = value
                elif field_def["type"] == "checkbox":
                    checked = bool(value)
                    locator = page.locator(f'input[name="{field}"]')
                    if checked:
                        if not await locator.is_checked():
                            await locator.check()
                    else:
                        if await locator.is_checked():
                            await locator.uncheck()
                    step_data[field] = checked
                elif field_def["type"] == "radio":
                    await page.check(f'input[name="{field}"][value="{value}"]')
                    step_data[field] = value
                elif field_def["type"] == "textarea":
                    await page.fill(f'textarea[name="{field}"]', str(value))
                    step_data[field] = value
                else:
                    await page.fill(f'input[name="{field}"]', str(value))
                    step_data[field] = value
            except Exception as e:
                print(f"Skipping field '{field}' due to error: {e}")
                continue

        all_form_data[page.url] = step_data
        await page.screenshot(path=f"application_step_{step_idx+1}.png")

        try:
            submit_btn = page.locator('input[type="submit"][value="Submit"]')
            if await submit_btn.is_visible():
                print("On final step. Not submitting—leaving for user review.")
                await page.screenshot(path=f"application_final_step.png")
                break

            save_next_input = page.locator('input[type="submit"][value="Save & Next"]')
            save_next_button = page.locator('button[type="submit"]:has-text("Save & Next")')

            if await save_next_input.is_visible():
                await save_next_input.click()
                print("Clicked Save & Next input button, waiting for next step...")
                await asyncio.sleep(2)
            elif await save_next_button.is_visible():
                await save_next_button.click()
                print("Clicked Save & Next button, waiting for next step...")
                await asyncio.sleep(2)
            else:
                print("Save & Next button not found or not visible.")
        except Exception as e:
            print(f"Error clicking Save & Next: {e}")
            break

    return all_form_data, uploaded_files

async def run_automation(user_json):
    session = get_session()
    email = user_json["student_email"]
    registered, _ = is_user_registered(email)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        try:
            reg_result = None
            password = None

            if not registered:
                await page.goto("https://application.ihm.edu.au/register_applicant/")
                reg_result = await fill_registration(page, user_json)
                if reg_result == "registered":
                    password = make_password(user_json["student_first_name"])
                    await register_user(session, user_json, password)
                elif reg_result == "already_registered":
                    print("User already exists on portal. Proceeding to login flow.")
                    password = get_password_for_email(session, email)
                    if not password:
                        raise Exception(f"Could not retrieve password for {email} from DB after portal said already registered.")
                else:
                    raise Exception("Registration failed for an unknown reason.")
                await page.wait_for_url("**/applicant/", timeout=20000)
            else:
                print(f"User {email} is already registered (DB). Logging in.")
                password = get_password_for_email(session, email)
                if not password:
                    raise Exception(f"No password found in DB for already registered user {email}.")

                await page.goto("https://application.ihm.edu.au/")
                await login(page, email, password)
                await page.goto("https://application.ihm.edu.au/applicant/")

            course_key = user_json.get("course", "Bachelor of Nursing")
            await select_course(page, course_key)

            app_data, files = await fill_application(page, user_json)
            await log_application_submission(session, email, course_key, app_data, files)

            form_url = page.url  
            ok = run_autofill_email_agent(
                {
                    "first_name": user_json.get("student_first_name"),
                    "email": email
                },
                password,
                form_url
            )
            if ok:
                print(f"Autofill email sent successfully to {email}")
            else:
                print(f"Failed to send autofill email to {email}")

            return {
                "status": "ok",
                "message": f"Autofill successful. Mail sent to {email}.",
                "form_url": form_url
            }
        except Exception as e:
            try:
                await page.screenshot(path="automation_error.png")
            except Exception:
                pass
            print("Error during automation:", e)
            raise
        finally:
            await browser.close()
