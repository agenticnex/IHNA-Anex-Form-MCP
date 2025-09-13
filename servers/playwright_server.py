import asyncio
import sys
import os

if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uvicorn

from mcp_automation.agents import run_automation

app = FastAPI(title="Playwright MCP Server")

@app.post("/autofill")
async def autofill(req: Request):
    user_json = await req.json()
    try:
        result = await run_automation(user_json)
        return JSONResponse(result, status_code=200)
    except Exception as e:
        return JSONResponse({"status": "error", "error": str(e)}, status_code=200)

if __name__ == "__main__":
    uvicorn.run("servers.playwright_server:app", host="127.0.0.1", port=8010, reload=False)
