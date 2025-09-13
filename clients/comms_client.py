import os
import httpx
from dotenv import load_dotenv

load_dotenv()

COMMS_URL = os.getenv("COMMS_SERVER_URL", "http://127.0.0.1:8020")

def send_autofill_email(user: dict, password: str, form_url: str) -> bool:
    """
    Call Comms MCP Server to send initial autofill-complete email.
    """
    try:
        r = httpx.post(
            f"{COMMS_URL}/email/autofill",
            json={"user": user, "password": password, "form_url": form_url}
        )
        r.raise_for_status()
        return r.json().get("sent", False)
    except Exception:
        return False

def send_submission_success(user: dict, schedule_link: str) -> bool:
    """
    Call Comms MCP Server to send submission-success email.
    """
    try:
        r = httpx.post(
            f"{COMMS_URL}/email/submission-success",
            json={"user": user, "schedule_link": schedule_link}
        )
        r.raise_for_status()
        return r.json().get("sent", False)
    except Exception:
        return False

def list_slots() -> list:
    """
    Get available schedule slots (Mon–Fri, 9–5).
    """
    try:
        r = httpx.get(f"{COMMS_URL}/schedule/slots")
        r.raise_for_status()
        return r.json().get("slots", [])
    except Exception:
        return []

def book_slot(email: str, start: str, end: str) -> str | None:
    """
    Book a schedule slot via Google/Outlook and return meeting link.
    """
    try:
        r = httpx.post(
            f"{COMMS_URL}/schedule/book",
            json={"email": email, "start": start, "end": end}
        )
        r.raise_for_status()
        return r.json().get("meet_link")
    except Exception:
        return None
