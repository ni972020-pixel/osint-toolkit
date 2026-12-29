"""IP OSINT — geolocation + reverse DNS + basic ASN."""

from typing import Dict

import requests
import socket

def reverse_dns(ip: str) -> str:
    try:
        return socket.gethostbyaddr(ip)[0]
    except Exception:
        return ""

def geo(ip: str) -> Dict:
    # free public endpoint, no key required
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,zip,lat,lon,isp,org,as,query", timeout=8)
        return r.json()
    except Exception as e:
        return {"error": str(e)}

def run(ip: str) -> Dict:
    return {
        "ip": ip,
        "reverse_dns": reverse_dns(ip),
        "geo": geo(ip),
    }
