import json
from datetime import datetime, timezone
from typing import Any, Dict, Optional

try:
    from config import HIBP_API_KEY, FIREBASE_CREDENTIALS, FIREBASE_COLLECTION
except ImportError:
    HIBP_API_KEY = ""
    FIREBASE_CREDENTIALS = ""
    FIREBASE_COLLECTION = "osint_reports"

_firebase_app = None

def get_firebase():
    global _firebase_app
    if not FIREBASE_CREDENTIALS:
        return None
    if _firebase_app is None:
        import firebase_admin
        from firebase_admin import credentials, firestore
        cred = credentials.Certificate(FIREBASE_CREDENTIALS)
        _firebase_app = firebase_admin.initialize_app(cred)
    return firestore.client()

def save_report(module: str, target: str, data: Dict[str, Any]) -> Optional[str]:
    db = get_firebase()
    if db is None:
        return None
    doc = {
        "module": module,
        "target": target,
        "data": data,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    ref = db.collection(FIREBASE_COLLECTION).add(doc)
    return ref[1].id

def print_json(data: Any):
    print(json.dumps(data, indent=2, ensure_ascii=False, default=str))
