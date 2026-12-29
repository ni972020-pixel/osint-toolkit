"""Domain OSINT — WHOIS + DNS records."""

from typing import Any, Dict, List

import dns.resolver
import whois

def get_whois(domain: str) -> Dict[str, Any]:
    try:
        w = whois.whois(domain)
        return {
            "registrar": w.registrar,
            "creation_date": str(w.creation_date),
            "expiration_date": str(w.expiration_date),
            "updated_date": str(w.updated_date),
            "name_servers": w.name_servers,
            "status": w.status,
            "emails": w.emails,
            "org": w.org,
            "country": w.country,
        }
    except Exception as e:
        return {"error": str(e)}

def get_dns(domain: str) -> Dict[str, List[str]]:
    records = {}
    for rtype in ["A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA"]:
        try:
            answers = dns.resolver.resolve(domain, rtype)
            records[rtype] = [str(r) for r in answers]
        except Exception:
            records[rtype] = []
    return records

def run(domain: str) -> Dict:
    domain = domain.lower().strip().removeprefix("http://").removeprefix("https://").split("/")[0]
    return {
        "domain": domain,
        "whois": get_whois(domain),
        "dns": get_dns(domain),
    }
