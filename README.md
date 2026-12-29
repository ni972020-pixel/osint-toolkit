# OSINT Toolkit

Lightweight modular OSINT tool for passive reconnaissance.

## Features
- **Username** — check availability / presence across 30+ platforms
- **Email** — basic validation + breach check (HaveIBeenPwned API key optional)
- **Domain** — WHOIS, DNS records, subdomains (passive)
- **IP** — geolocation, reverse DNS, ASN
- **Phone** — carrier / region lookup (libphonenumber)
- **Social** — quick profile links aggregation
- Optional **Firebase** backend for saving reports (Firestore)

## Install

```bash
git clone https://github.com/ni972020-pixel/osint-toolkit.git
cd osint-toolkit
pip install -r requirements.txt
```

## Usage

```bash
python main.py username johndoe
python main.py email test@example.com
python main.py domain example.com
python main.py ip 8.8.8.8
python main.py phone +12025550123
python main.py social johndoe
```

All commands support `--json` for machine-readable output and `--save` to store results in Firebase (if configured).

## Configuration

Copy `config.example.py` → `config.py` and fill in optional keys:

```python
HIBP_API_KEY = ""          # HaveIBeenPwned
FIREBASE_CREDENTIALS = ""  # path to serviceAccount.json or leave empty
FIREBASE_COLLECTION = "osint_reports"
```

Firebase is completely optional. The tool works fully offline / without any backend.

## Legal

Use only on targets you are authorized to investigate. Passive OSINT only — no active scanning, no brute-force, no credential stuffing.
