import json
from agents.autofill_agent import run_autofill_agent


def run_test():
    with open("user_data/test_user.json", "r", encoding="utf-8") as f:
        user_json = json.load(f)

    print("Starting test workflow for:", user_json.get("student_email"))

    result = run_autofill_agent(user_json)
    print("Workflow result:", result)

if __name__ == "__main__":
    run_test()
