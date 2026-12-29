"""Phone number OSINT using libphonenumber."""

from typing import Dict

import phonenumbers
from phonenumbers import carrier, geocoder, timezone

def run(number: str) -> Dict:
    try:
        parsed = phonenumbers.parse(number, None)
        valid = phonenumbers.is_valid_number(parsed)
        return {
            "input": number,
            "e164": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164),
            "international": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
            "national": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL),
            "valid": valid,
            "possible": phonenumbers.is_possible_number(parsed),
            "country_code": parsed.country_code,
            "region": geocoder.description_for_number(parsed, "en"),
            "carrier": carrier.name_for_number(parsed, "en"),
            "timezones": list(timezone.time_zones_for_number(parsed)),
            "number_type": phonenumbers.number_type(parsed).name if valid else None,
        }
    except Exception as e:
        return {"input": number, "error": str(e)}
