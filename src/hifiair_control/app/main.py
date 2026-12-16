from __future__ import annotations
import os
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from .modem import MockModem, SerialModem, UssdError

MODE = os.getenv("HIFIAIR_MODE", "mock").lower()
TOKEN = os.getenv("HIFIAIR_API_TOKEN", "")
if MODE not in {"mock", "serial"}:
    raise RuntimeError("HIFIAIR_MODE must be mock or serial")
if MODE == "serial":
    if not TOKEN or len(TOKEN) < 24:
        raise RuntimeError("Serial mode requires HIFIAIR_API_TOKEN (at least 24 characters)")
    DEVICE = os.getenv("HIFIAIR_SERIAL_DEVICE", "")
    if not DEVICE:
        raise RuntimeError("Serial mode requires HIFIAIR_SERIAL_DEVICE")
    modem = SerialModem(DEVICE, int(os.getenv("HIFIAIR_SERIAL_BAUD", "115200")))
else:
    modem = MockModem()

app = FastAPI(title="HiFiAir Control", version="0.1.0", docs_url=None, redoc_url=None)
WEB = Path(__file__).resolve().parent.parent / "web"

class CodeRequest(BaseModel):
    code: str = Field(min_length=1, max_length=64)

class Result(BaseModel):
    status: str
    message: str = ""
    dcs: Optional[int] = None
    raw: str = ""

@app.get("/")
def dashboard():
    return FileResponse(WEB / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "mode": MODE, "board": "PBF3i_N11", "hardware_integration": "mock" if MODE == "mock" else "serial-configured"}

async def authorize(request: Request, authorization: Optional[str]):
    if MODE == "mock":
        return
    if authorization != f"Bearer {TOKEN}":
        raise HTTPException(401, "Authentication required")
    origin = request.headers.get("origin")
    if origin:
        host = request.headers.get("host", "")
        if origin not in (f"http://{host}", f"https://{host}"):
            raise HTTPException(403, "Cross-origin request rejected")

def pack(result):
    return {"status": result.status, "message": result.message, "dcs": result.dcs, "raw": result.raw}

@app.post("/api/ussd/send")
async def ussd_send(body: CodeRequest, request: Request, authorization: Optional[str] = Header(default=None)):
    await authorize(request, authorization)
    try:
        return pack(modem.send(body.code))
    except UssdError as exc:
        raise HTTPException(400, str(exc))

@app.post("/api/ussd/reply")
async def ussd_reply(body: CodeRequest, request: Request, authorization: Optional[str] = Header(default=None)):
    await authorize(request, authorization)
    try:
        return pack(modem.reply(body.code))
    except UssdError as exc:
        raise HTTPException(400, str(exc))

@app.post("/api/ussd/cancel")
async def ussd_cancel(request: Request, authorization: Optional[str] = Header(default=None)):
    await authorize(request, authorization)
    try:
        return pack(modem.cancel())
    except UssdError as exc:
        raise HTTPException(400, str(exc))
