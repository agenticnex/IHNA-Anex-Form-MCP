import os
import httpx
from dotenv import load_dotenv

load_dotenv()

AUTOMATION_URL = os.getenv("AUTOMATION_SERVER_URL", "http://127.0.0.1:8010")

def trigger_autofill(user_json: dict) -> dict:
    """
    Call Playwright MCP Server to perform autofill workflow.
    """
    try:
        r = httpx.post(f"{AUTOMATION_URL}/autofill", json=user_json, timeout=180.0)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        return {"status": "error", "error": str(e)}
