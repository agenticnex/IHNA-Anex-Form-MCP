from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uvicorn
import asyncio

from agents.autofill_agent import run_autofill_agent
from agents.comms_agent import run_autofill_email_agent

app = FastAPI(title="Webhook Server")

@app.post("/webhook")
async def receive_webhook(req: Request):
    """
    Entry point: receives user_json payload and runs the autofill workflow.
    """
    user_json = await req.json()

    try:
        autofill_result = run_autofill_agent(user_json)

        if autofill_result.get("status") != "ok":
            return JSONResponse({"status": "error", "details": autofill_result}, status_code=500)

        # Step 2 → Send Autofill Email
        user = autofill_result["user"]
        password = user.get("password")
        form_url = autofill_result["form_url"]

        email_sent = run_autofill_email_agent(user, password, form_url)

        return JSONResponse({
            "status": "ok",
            "autofill": autofill_result,
            "email_sent": email_sent
        })

    except Exception as e:
        return JSONResponse({"status": "error", "error": str(e)}, status_code=500)


if __name__ == "__main__":
    uvicorn.run("webhook_server:app", host="0.0.0.0", port=8030, reload=True)
