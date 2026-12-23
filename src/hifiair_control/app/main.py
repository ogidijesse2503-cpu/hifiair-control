from __future__ import annotations

import hashlib
import hmac
import logging
import os
import secrets
import threading
import time
from collections import defaultdict, deque
from pathlib import Path
from typing import Optional
from urllib.parse import urlsplit

from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field

from hifiair_ussd import UssdController, UssdError
from hifiair_ussd.transport import PySerialTransport
from .qualification import router as qualification_router

MODE = os.getenv("HIFIAIR_MODE", "mock").lower()
TOKEN = os.getenv("HIFIAIR_API_TOKEN", "")
if MODE not in {"mock", "serial"}:
    raise RuntimeError("HIFIAIR_MODE must be mock or serial")
if MODE == "serial":
    if not TOKEN or len(TOKEN) < 24:
        raise RuntimeError("Serial mode requires HIFIAIR_API_TOKEN (at least 24 characters)")
    DEVICE = os.getenv("HIFIAIR_SERIAL_DEVICE", "")
    if not DEVICE:
        raise RuntimeError("Serial mode requires an explicitly verified HIFIAIR_SERIAL_DEVICE")
    transport = PySerialTransport(DEVICE, int(os.getenv("HIFIAIR_SERIAL_BAUD", "115200")))
else:
    class MockAtTransport:
        """Deterministic interactive mock. It never opens a port or contacts a carrier."""
        def __init__(self) -> None:
            self.active = False

        def command(self, command: str, timeout: float) -> list[str]:
            if command == "AT+CUSD=2":
                self.active = False
                return ["OK"]
            if command.startswith("AT+CUSD=1,"):
                if self.active:
                    self.active = False
                    return ['+CUSD: 0,"DEMO MODE completed. No carrier request was sent.",15', "OK"]
                self.active = True
                return ['+CUSD: 1,"DEMO MODE: enter any short reply. No carrier request was sent.",15', "OK"]
            return ["ERROR"]

    transport = MockAtTransport()

controller = UssdController(transport, timeout=float(os.getenv("HIFIAIR_USSD_TIMEOUT", "120")))
app = FastAPI(title="HiFiAir Control", version="0.2.0", docs_url=None, redoc_url=None)
WEB = Path(__file__).resolve().parent.parent / "web"
app.include_router(qualification_router)
logger = logging.getLogger("hifiair_control.audit")

ALLOWED_HOSTS = {
    value.strip().lower()
    for value in os.getenv("HIFIAIR_ALLOWED_HOSTS", "localhost,127.0.0.1,::1").split(",")
    if value.strip()
}
CONFIGURED_ORIGINS = {
    value.strip().rstrip("/")
    for value in os.getenv("HIFIAIR_ALLOWED_ORIGINS", "").split(",")
    if value.strip()
}
RATE_LIMIT = int(os.getenv("HIFIAIR_RATE_LIMIT", "20"))
RATE_WINDOW = 60.0
BODY_LIMIT = 2048
_rate_lock = threading.Lock()
_rate_events: dict[str, deque[float]] = defaultdict(deque)
_session_lock = threading.RLock()
_session_owner: Optional[str] = None

class CodeRequest(BaseModel):
    code: str = Field(min_length=1, max_length=64)

class ReplyRequest(BaseModel):
    code: str = Field(min_length=1, max_length=40)

def _client_key(request: Request) -> str:
    # Do not trust X-Forwarded-For unless a separately configured trusted proxy is added.
    return request.client.host if request.client else "unknown"

def _principal(request: Request, authorization: Optional[str]) -> str:
    session_cookie = request.cookies.get("hifiair_session", "")
    if len(session_cookie) < 32:
        raise HTTPException(401, "Open the dashboard first to establish a local session")
    token = ""
    if MODE == "serial":
        expected = f"Bearer {TOKEN}"
        if not authorization or not hmac.compare_digest(authorization, expected):
            raise HTTPException(401, "Authentication required")
        token = TOKEN
    elif authorization and authorization.startswith("Bearer "):
        token = authorization[7:]
    token_fingerprint = hashlib.sha256(token.encode("utf-8")).hexdigest() if token else "mock"
    return hashlib.sha256((session_cookie + ":" + token_fingerprint).encode("utf-8")).hexdigest()

@app.middleware("http")
async def request_boundary(request: Request, call_next):
    host_header = request.headers.get("host", "")
    try:
        host = urlsplit("//" + host_header).hostname
    except ValueError:
        host = None
    if not host or host.lower() not in ALLOWED_HOSTS:
        return JSONResponse({"detail": "Host is not allowed"}, status_code=400)

    if request.method in {"POST", "PUT", "PATCH", "DELETE"} and request.url.path.startswith("/api/"):
        length = request.headers.get("content-length")
        if request.method in {"POST", "PUT", "PATCH"} and not length:
            return JSONResponse({"detail": "Content-Length is required for API writes"}, status_code=411)
        if length:
            try:
                if int(length) > BODY_LIMIT:
                    return JSONResponse({"detail": "Request body is too large"}, status_code=413)
            except ValueError:
                return JSONResponse({"detail": "Invalid content length"}, status_code=400)
        origin = request.headers.get("origin")
        if not origin:
            return JSONResponse({"detail": "Origin header is required"}, status_code=403)
        parsed = urlsplit(origin)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc or parsed.path not in {"", "/"} or parsed.query or parsed.fragment:
            return JSONResponse({"detail": "Invalid Origin header"}, status_code=403)
        allowed = CONFIGURED_ORIGINS or {f"{request.url.scheme}://{host_header}".rstrip("/")}
        if origin.rstrip("/") not in allowed:
            return JSONResponse({"detail": "Cross-origin request rejected"}, status_code=403)
        now = time.monotonic()
        key = _client_key(request)
        with _rate_lock:
            events = _rate_events[key]
            while events and now - events[0] >= RATE_WINDOW:
                events.popleft()
            if len(events) >= RATE_LIMIT:
                return JSONResponse({"detail": "Rate limit exceeded; wait before retrying"}, status_code=429)
            events.append(now)

    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Cache-Control"] = "no-store"
    return response

@app.get("/")
def dashboard(request: Request):
    response = FileResponse(WEB / "index.html", headers={"Cache-Control": "no-store"})
    # Keep the browser's session stable across refreshes so an active USSD menu
    # remains owned by the same browser tab/session.
    session_cookie = request.cookies.get("hifiair_session", "")
    if len(session_cookie) < 32:
        response.set_cookie(
            "hifiair_session",
            secrets.token_urlsafe(32),
            httponly=True,
            secure=request.url.scheme == "https",
            samesite="strict",
            max_age=3600,
            path="/",
        )
    return response

@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "mode": MODE,
        "board": "PBF3i_N11",
        "hardware_integration": "mock" if MODE == "mock" else "serial-configured",
        "firmware_flashable": False,
        "ussd_timeout_seconds": controller._timeout,
    }

def _pack(result) -> dict:
    status_names = {
        0: "complete", 1: "reply_required", 2: "terminated",
        3: "other_client", 4: "unsupported", 5: "timeout",
    }
    return {
        "status": status_names.get(result.status, "unknown"),
        "message": result.message,
        "dcs": result.dcs,
        "session_active": result.session_active,
    }

@app.post("/api/ussd/send")
def ussd_send(body: CodeRequest, request: Request, authorization: Optional[str] = Header(default=None)):
    global _session_owner
    owner = _principal(request, authorization)
    with _session_lock:
        try:
            result = controller.start(body.code)
        except UssdError as exc:
            logger.info("ussd operation=send outcome=rejected reason=validation_or_session")
            raise HTTPException(409, str(exc)) from exc
        _session_owner = owner if result.session_active else None
    logger.info("ussd operation=send outcome=%s", "session_open" if result.session_active else "complete")
    return _pack(result)

@app.post("/api/ussd/reply")
def ussd_reply(body: ReplyRequest, request: Request, authorization: Optional[str] = Header(default=None)):
    global _session_owner
    owner = _principal(request, authorization)
    with _session_lock:
        if _session_owner != owner:
            raise HTTPException(403, "This USSD session belongs to another browser session")
        try:
            result = controller.reply(body.code)
        except UssdError as exc:
            logger.info("ussd operation=reply outcome=rejected reason=validation_or_session")
            raise HTTPException(409, str(exc)) from exc
        if not result.session_active:
            _session_owner = None
    logger.info("ussd operation=reply outcome=%s", "session_open" if result.session_active else "complete")
    return _pack(result)

@app.get("/api/ussd/unsolicited")
def ussd_unsolicited(request: Request, authorization: Optional[str] = Header(default=None)):
    """Deliver late/network-initiated +CUSD notifications to the local dashboard."""
    owner = _principal(request, authorization)
    with _session_lock:
        if _session_owner not in {None, owner}:
            raise HTTPException(403, "This USSD session belongs to another browser session")
        pending = transport.pending_unsolicited() if hasattr(transport, "pending_unsolicited") else []
        results = controller.consume_unsolicited(pending)
        if results:
            logger.info("ussd operation=unsolicited outcome=received count=%d", len(results))
        return {
            "events": [
                {
                    "status": "reply_required" if item.session_active else "complete",
                    "message": item.message,
                    "dcs": item.dcs,
                    "session_active": item.session_active,
                }
                for item in results
            ],
            "session_active": controller.session_active,
        }


@app.post("/api/ussd/cancel")
def ussd_cancel(request: Request, authorization: Optional[str] = Header(default=None)):
    global _session_owner
    owner = _principal(request, authorization)
    with _session_lock:
        if _session_owner not in {None, owner}:
            raise HTTPException(403, "This USSD session belongs to another browser session")
        try:
            controller.cancel()
        except UssdError as exc:
            raise HTTPException(409, str(exc)) from exc
        _session_owner = None
    logger.info("ussd operation=cancel outcome=terminated")
    return {"status": "terminated", "message": "USSD session cancelled.", "dcs": None, "session_active": False}
