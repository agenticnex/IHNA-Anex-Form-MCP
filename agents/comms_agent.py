import os
import json
from dotenv import load_dotenv

from clients.comms_client import (
    send_autofill_email,
    send_submission_success,
    list_slots,
    book_slot
)

load_dotenv()

COMMS_SERVER_URL = os.getenv("COMMS_SERVER_URL", "http://127.0.0.1:8020")

def run_autofill_email_agent(user: dict, password: str, form_url: str) -> bool:
    """
    Sends the initial autofill complete email.
    """
    ok = send_autofill_email(user, password, form_url)
    if not ok:
        print(f"⚠️ Failed to send autofill email to {user.get('email')}")
    return ok

def run_submission_success_agent(user: dict, schedule_link: str = None) -> bool:
    """
    Sends the submission success email with scheduling link.
    """
    if schedule_link is None:
        schedule_link = f"{COMMS_SERVER_URL}/schedule"
    ok = send_submission_success(user, schedule_link)
    if not ok:
        print(f"⚠️ Failed to send submission success email to {user.get('email')}")
    return ok

def get_available_slots() -> list:
    """
    List available schedule slots (Mon–Fri, 9–5).
    """
    return list_slots()

def book_meeting_slot(email: str, start: str, end: str) -> str | None:
    """
    Book a Google Meet/Teams slot and return the meeting link.
    """
    link = book_slot(email, start, end)
    if not link:
        print(f"⚠️ Failed to book slot for {email}")
    return link

if __name__ == "__main__":
    with open("user_data/test_user.json", "r", encoding="utf-8") as f:
        user_json = json.load(f)

    slots = get_available_slots()
    print("Available slots:", slots[:3])

    if slots:
        link = book_meeting_slot(user_json["student_email"], slots[0]["start"], slots[0]["end"])
        print("Booked slot:", link)
