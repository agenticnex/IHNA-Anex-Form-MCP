

import os
import json
import requests
from dotenv import load_dotenv
from mcp_automation.utils import is_user_registered, make_password, save_user_json
from clients.autofill_client import trigger_autofill
load_dotenv()

BASE_URL = os.getenv("AUTOMATION_SERVER_URL", "http://127.0.0.1:8010")
AUTOMATION_SERVER_URL = f"{BASE_URL.rstrip('/')}/autofill"

def run_autofill_agent(user_json: dict) -> dict:
    """
    Orchestrates the autofill workflow.
    Delegates browser automation to the Playwright MCP Server.
    """
    email = user_json.get("student_email")
    first_name = user_json.get("student_first_name", "")
    registered, _ = is_user_registered(email)

    password = make_password(first_name)

    result = trigger_autofill(user_json) or {}
    if not result or result.get("status") != "ok":
        return {"status": "error", "error": result.get("error", "Unknown error")}

    return result

if __name__ == "__main__":
    with open("user_data/test_user.json", "r", encoding="utf-8") as f:
        user_json = json.load(f)
    print(run_autofill_agent(user_json))
