import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "465"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
MAIL_FROM = os.getenv("MAIL_FROM", SMTP_USER)

TEMPLATES_PATH = os.path.join(os.path.dirname(__file__), "templates")

def _load_template(filename: str) -> str:
    path = os.path.join(TEMPLATES_PATH, filename)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def _send_email(to_email: str, subject: str, html_body: str) -> bool:
    try:
        msg = MIMEMultipart("alternative")
        msg["From"] = MAIL_FROM
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.attach(MIMEText(html_body, "html"))

        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
            server.login(SMTP_USER, SMTP_PASS)
            server.sendmail(MAIL_FROM, [to_email], msg.as_string())
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False

def send_autofill_email(user: dict, password: str, form_url: str) -> bool:
    template = _load_template("autofill_notification.html")
    html_body = template.format(
        first_name=user.get("first_name") or user.get("student_first_name") or "",
        email=user.get("email", ""),
        password=password,
        form_url=form_url
    )
    return _send_email(user.get("email"), "Application Autofill Complete", html_body)

def send_submission_success_email(user: dict, schedule_link: str) -> bool:
    template = _load_template("successful_submission.html")
    html_body = template.format(
        first_name=user.get("first_name") or user.get("student_first_name") or "",
        schedule_link=schedule_link
    )
    return _send_email(user.get("email"), "Application Submitted Successfully", html_body)
