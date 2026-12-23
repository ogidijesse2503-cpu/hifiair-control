"""Local APN profile and operator qualification evidence APIs.

These endpoints manage application-side reference data only. They do not
apply APN settings to the router, change bands, or query the modem.
"""
from __future__ import annotations

import csv
import io
import re
import threading
from datetime import datetime, timezone
from typing import Literal, Optional
from uuid import uuid4

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field, field_validator

router = APIRouter(prefix="/api", tags=["local qualification"])
_lock = threading.RLock()
_profiles: dict[str, dict] = {}
_diagnostics: list[dict] = []
_MAX_DIAGNOSTICS = 500

_OPERATOR = Literal["MTN", "Airtel", "Glo", "T2", "Other"]
_RAT = Literal["LTE", "UMTS", "GSM", "EDGE", "Unknown"]


def _require_browser_session(request: Request) -> None:
    if len(request.cookies.get("hifiair_session", "")) < 32:
        raise HTTPException(401, "Open the local dashboard to establish a browser session")


class ApnProfileInput(BaseModel):
    operator: _OPERATOR
    label: str = Field(min_length=1, max_length=48)
    apn: str = Field(min_length=1, max_length=100)
    auth_type: Literal["none", "pap", "chap"] = "none"
    ip_type: Literal["ipv4", "ipv6", "ipv4v6"] = "ipv4v6"

    @field_validator("label")
    @classmethod
    def clean_label(cls, value: str) -> str:
        value = value.strip()
        if not value or any(ord(c) < 32 for c in value):
            raise ValueError("Profile label must be printable text")
        return value

    @field_validator("apn")
    @classmethod
    def clean_apn(cls, value: str) -> str:
        value = value.strip().lower()
        if not re.fullmatch(r"[a-z0-9](?:[a-z0-9.-]{0,98}[a-z0-9])?", value):
            raise ValueError("APN must contain only hostname-style characters")
        return value


class DiagnosticInput(BaseModel):
    operator: _OPERATOR
    home_plmn: Optional[str] = Field(default=None, pattern=r"^\d{5,6}$")
    serving_plmn: Optional[str] = Field(default=None, pattern=r"^\d{5,6}$")
    rat: _RAT = "Unknown"
    earfcn: Optional[int] = Field(default=None, ge=0, le=262143)
    band: Optional[str] = Field(default=None, max_length=12)
    rsrp_dbm: Optional[float] = Field(default=None, ge=-160, le=0)
    rsrq_db: Optional[float] = Field(default=None, ge=-40, le=20)
    sinr_db: Optional[float] = Field(default=None, ge=-30, le=60)
    apn: Optional[str] = Field(default=None, max_length=100)
    data_session: Literal["connected", "failed", "not_tested"] = "not_tested"
    ussd: Literal["passed", "failed", "not_tested"] = "not_tested"
    notes: str = Field(default="", max_length=500)

    @field_validator("notes")
    @classmethod
    def clean_notes(cls, value: str) -> str:
        value = "".join(c for c in value if c in "\n\t" or ord(c) >= 32).strip()
        value = re.sub(r"(?i)\b(?:imei|imsi|iccid)\s*[:=]?\s*\d{10,22}\b", "[redacted-id]", value)
        return re.sub(r"(?<!\d)\d{14,22}(?!\d)", "[redacted-number]", value)


@router.get("/apn/profiles")
def list_apn_profiles(request: Request):
    _require_browser_session(request)
    with _lock:
        return {"profiles": list(_profiles.values()), "applies_to_router": False}


@router.post("/apn/profiles", status_code=201)
def create_apn_profile(body: ApnProfileInput, request: Request):
    _require_browser_session(request)
    profile = {
        "id": str(uuid4()),
        **body.model_dump(),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "applies_to_router": False,
    }
    with _lock:
        if len(_profiles) >= 100:
            raise HTTPException(409, "Profile limit reached; remove an unused profile first")
        if any(p["operator"] == body.operator and p["label"].casefold() == body.label.casefold()
               for p in _profiles.values()):
            raise HTTPException(409, "A profile with this operator and label already exists")
        _profiles[profile["id"]] = profile
    return profile


@router.delete("/apn/profiles/{profile_id}")
def delete_apn_profile(profile_id: str, request: Request):
    _require_browser_session(request)
    with _lock:
        if _profiles.pop(profile_id, None) is None:
            raise HTTPException(404, "APN profile not found")
    return {"deleted": True, "applies_to_router": False}


@router.post("/diagnostics")
def record_diagnostic(body: DiagnosticInput, request: Request):
    _require_browser_session(request)
    record = {"recorded_at": datetime.now(timezone.utc).isoformat(), **body.model_dump()}
    with _lock:
        _diagnostics.append(record)
        if len(_diagnostics) > _MAX_DIAGNOSTICS:
            del _diagnostics[:len(_diagnostics) - _MAX_DIAGNOSTICS]
    return {"recorded": True, "recorded_at": record["recorded_at"], "count": len(_diagnostics)}


@router.get("/diagnostics")
def list_diagnostics(request: Request):
    _require_browser_session(request)
    with _lock:
        return {"records": list(_diagnostics), "limit": _MAX_DIAGNOSTICS}


@router.get("/diagnostics/export.csv")
def export_diagnostics(request: Request):
    _require_browser_session(request)
    with _lock:
        rows = list(_diagnostics)
    fields = [
        "recorded_at", "operator", "home_plmn", "serving_plmn", "rat",
        "earfcn", "band", "rsrp_dbm", "rsrq_db", "sinr_db", "apn",
        "data_session", "ussd", "notes",
    ]
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    for row in rows:
        safe_row = {}
        for key, value in row.items():
            if isinstance(value, str) and value.startswith(("=", "+", "-", "@", "\t", "\r")):
                value = "'" + value
            safe_row[key] = value
        writer.writerow(safe_row)
    stream.seek(0)
    return StreamingResponse(
        iter([stream.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="kogidi-ranger-operator-diagnostics.csv"'},
    )
