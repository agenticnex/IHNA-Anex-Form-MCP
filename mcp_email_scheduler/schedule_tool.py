import os
from datetime import datetime, timedelta, time
import pytz
from dotenv import load_dotenv

from google.oauth2 import service_account
from googleapiclient.discovery import build

load_dotenv()

TIMEZONE = os.getenv("TIMEZONE", "Australia/Sydney")
GOOGLE_CREDS_PATH = os.getenv("GOOGLE_CREDS_PATH")
GOOGLE_CALENDAR_ID = os.getenv("GOOGLE_CALENDAR_ID", "primary")

def generate_weekday_slots(days_ahead: int = 7, start_hour: int = 9, end_hour: int = 17):
    """
    Generate available slots (Mon–Fri, 9–5).
    """
    tz = pytz.timezone(TIMEZONE)
    now = datetime.now(tz)
    slots = []
    for i in range(days_ahead):
        day = now + timedelta(days=i)
        if day.weekday() >= 5:  
            continue
        for hour in range(start_hour, end_hour):
            start = tz.localize(datetime.combine(day.date(), time(hour, 0)))
            end = start + timedelta(hours=1)
            slots.append({
                "label": f"{start.strftime('%a %d %b %Y %H:%M')}",
                "start": start.isoformat(),
                "end": end.isoformat()
            })
    return slots

def schedule_google_meet(user_email: str, start: str, end: str) -> str:
    """
    Book a Google Meet event if creds available, else return dummy link.
    """
    try:
        if not GOOGLE_CREDS_PATH or not os.path.exists(GOOGLE_CREDS_PATH):
            return f"https://meet.google.com/dummy-{start[-5:].replace(':','')}"

        creds = service_account.Credentials.from_service_account_file(
            GOOGLE_CREDS_PATH,
            scopes=["https://www.googleapis.com/auth/calendar"]
        )
        service = build("calendar", "v3", credentials=creds)

        event = {
            "summary": "University Admissions Meeting",
            "location": "Online",
            "description": "Application submission discussion with admissions team",
            "start": {"dateTime": start, "timeZone": TIMEZONE},
            "end": {"dateTime": end, "timeZone": TIMEZONE},
            "attendees": [{"email": user_email}],
            "conferenceData": {
                "createRequest": {
                    "requestId": f"req-{datetime.now().timestamp()}",
                    "conferenceSolutionKey": {"type": "hangoutsMeet"}
                }
            }
        }

        created_event = service.events().insert(
            calendarId=GOOGLE_CALENDAR_ID,
            body=event,
            conferenceDataVersion=1
        ).execute()

        meet_link = created_event.get("hangoutLink", "")
        return meet_link or "https://meet.google.com/fallback"
    except Exception as e:
        print(f"Schedule error: {e}")
        return "https://meet.google.com/error"
