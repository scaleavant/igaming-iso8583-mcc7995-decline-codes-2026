#!/usr/bin/env python3
"""Zero-dependency ISO 8583 & MCC 7995 Decline Code Retry Validator (2026).
Usage: python retry_validator.py 9G 78 58 65 63 51
"""
import json
import sys
from pathlib import Path

DATA = json.loads((Path(__file__).parent / "decline_codes_mcc7995.json").read_text(encoding="utf-8"))
BY_CODE = {str(c.get("code", "")).upper(): c for c in DATA.get("codes", [])}


def lookup(code: str) -> dict:
    key = code.strip().upper().replace("ISO-", "").replace("CRD", "").strip()
    row = BY_CODE.get(key)
    if not row:
        return {"code": key, "found": False}
    return {
        "code": row.get("code"),
        "meaning": row.get("meaning"),
        "class": row.get("class"),
        "visa_category": row.get("visa_category"),
        "retry_allowed_visa": row.get("retry_allowed_visa"),
        "cascade_allowed": row.get("cascade_allowed"),
        "action": row.get("action_en"),
    }


if __name__ == "__main__":
    queries = sys.argv[1:] or ["9G", "78", "58", "65", "63", "51"]
    for q in queries:
        print(json.dumps(lookup(q), ensure_ascii=False))
