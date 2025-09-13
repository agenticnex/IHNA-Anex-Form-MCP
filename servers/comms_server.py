from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, HTMLResponse
import uvicorn

from mcp_email_scheduler.email_tool import send_autofill_email, send_submission_success_email
from mcp_email_scheduler.schedule_tool import generate_weekday_slots, schedule_google_meet

app = FastAPI(title="Comms MCP Server")

@app.post("/email/autofill")
async def email_autofill(req: Request):
    body = await req.json()
    user = body.get("user", {})
    password = body.get("password", "")
    form_url = body.get("form_url", "")
    ok = send_autofill_email(user, password, form_url)
    return JSONResponse({"sent": ok})

@app.post("/email/submission-success")
async def email_submission_success(req: Request):
    body = await req.json()
    user = body.get("user", {})
    schedule_link = body.get("schedule_link", "http://127.0.0.1:8020/schedule")
    ok = send_submission_success_email(user, schedule_link)
    return JSONResponse({"sent": ok})

@app.get("/schedule/slots")
async def slot_list():
    return JSONResponse({"slots": generate_weekday_slots(10)})

@app.post("/schedule/book")
async def schedule_book(req: Request):
    body = await req.json()
    email = body["email"]
    start = body["start"]
    end = body["end"]
    meet_link = schedule_google_meet(email, start, end)
    return JSONResponse({"meet_link": meet_link})

@app.get("/schedule")
async def schedule_page():
    html = """
    <!doctype html>
    <html>
    <head><title>Schedule Call</title></head>
    <body>
    <h2>Pick a time slot</h2>
    <input id="email" placeholder="your email" />
    <div id="slots"></div>
    <script>
    async function loadSlots(){
        let r = await fetch('/schedule/slots');
        let data = await r.json();
        let div = document.getElementById('slots');
        div.innerHTML = '';
        data.slots.forEach(slot=>{
            let btn = document.createElement('button');
            btn.textContent = slot.label;
            btn.onclick = async()=>{
                let email=document.getElementById('email').value;
                let res=await fetch('/schedule/book',{
                    method:'POST',
                    headers:{'Content-Type':'application/json'},
                    body:JSON.stringify({email:email,start:slot.start,end:slot.end})
                });
                let j=await res.json();
                alert('Meeting: '+j.meet_link);
            };
            div.appendChild(btn);
            div.appendChild(document.createElement('br'));
        });
    }
    loadSlots();
    </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html)

if __name__ == "__main__":
    uvicorn.run("servers.comms_server:app", host="127.0.0.1", port=8020, reload=True)
