"""Basic email OSINT — validation + optional HIBP breach check."""

import re
from typing import Dict, List

import requests

from utils import HIBP_API_KEY

EMAIL_RE = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

def validate(email: str) -> bool:
    return bool(EMAIL_RE.match(email))

def hibp_breaches(email: str) -> List[Dict]:
    if not HIBP_API_KEY:
        return []
    url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}"
    headers = {
        "hibp-api-key": HIBP_API_KEY,
        "user-agent": "osint-toolkit",
    }
    try:
        r = requests.get(url, headers=headers, timeout=10, params={"truncateResponse": "false"})
        if r.status_code == 200:
            return r.json()
        if r.status_code == 404:
            return []
        return [{"error": f"HIBP returned {r.status_code}"}]
    except Exception as e:
        return [{"error": str(e)}]

def run(email: str) -> Dict:
    valid = validate(email)
    result = {
        "email": email,
        "valid_format": valid,
        "breaches": [],
    }
    if valid:
        result["breaches"] = hibp_breaches(email)
        result["breach_count"] = len([b for b in result["breaches"] if "Name" in b])
    return result
