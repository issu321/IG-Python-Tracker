"""
Core Phone Number Tracking Engine
Author: issu321 | https://github.com/issu321
"""

import phonenumbers
from phonenumbers import geocoder, carrier, timezone, number_type, PhoneNumberType
import pycountry
from datetime import datetime
import json


class PhoneTracker:
    """Advanced phone number intelligence engine."""

    def __init__(self):
        self.history = []
        self.current_result = {}

    def parse_number(self, phone_input, default_region="US"):
        """Parse and validate phone number input."""
        try:
            # Handle various input formats
            cleaned = phone_input.strip().replace(" ", "").replace("-", "").replace("(", "").replace(")", "")
            if not cleaned.startswith("+"):
                if cleaned.startswith("00"):
                    cleaned = "+" + cleaned[2:]
                else:
                    cleaned = "+" + cleaned

            parsed = phonenumbers.parse(cleaned, default_region)
            is_valid = phonenumbers.is_valid_number(parsed)
            is_possible = phonenumbers.is_possible_number(parsed)

            return {
                "parsed": parsed,
                "valid": is_valid,
                "possible": is_possible,
                "e164": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164),
                "international": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
                "national": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL),
                "rfc3966": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.RFC3966),
                "raw_input": phone_input
            }
        except Exception as e:
            return {"error": str(e), "valid": False}

    def get_geolocation(self, parsed_number):
        """Extract geographic information."""
        try:
            country = geocoder.description_for_number(parsed_number, "en")
            country_code = phonenumbers.region_code_for_number(parsed_number)

            # Get detailed country info
            country_obj = pycountry.countries.get(alpha_2=country_code)
            official_name = getattr(country_obj, "official_name", country) if country_obj else country
            country_name = getattr(country_obj, "name", country) if country_obj else country

            # Timezones
            tzs = timezone.time_zones_for_number(parsed_number)

            return {
                "country": country_name,
                "official_name": official_name,
                "country_code": country_code,
                "region": geocoder.description_for_number(parsed_number, "en"),
                "timezones": list(tzs),
                "continent": self._get_continent(country_code)
            }
        except Exception as e:
            return {"error": str(e)}

    def get_carrier_info(self, parsed_number):
        """Extract carrier/network information."""
        try:
            carrier_name = carrier.name_for_number(parsed_number, "en")
            num_type = number_type(parsed_number)

            type_map = {
                PhoneNumberType.MOBILE: "Mobile",
                PhoneNumberType.FIXED_LINE: "Fixed Line / Landline",
                PhoneNumberType.FIXED_LINE_OR_MOBILE: "Fixed Line or Mobile",
                PhoneNumberType.TOLL_FREE: "Toll-Free",
                PhoneNumberType.PREMIUM_RATE: "Premium Rate",
                PhoneNumberType.VOIP: "VoIP",
                PhoneNumberType.PERSONAL_NUMBER: "Personal Number",
                PhoneNumberType.PAGER: "Pager",
                PhoneNumberType.UAN: "Universal Access Number",
                PhoneNumberType.UNKNOWN: "Unknown",
            }

            return {
                "carrier": carrier_name if carrier_name else "Unknown / Private",
                "line_type": type_map.get(num_type, "Unknown"),
                "is_mobile": num_type == PhoneNumberType.MOBILE,
                "is_voip": num_type == PhoneNumberType.VOIP,
                "is_toll_free": num_type == PhoneNumberType.TOLL_FREE,
            }
        except Exception as e:
            return {"error": str(e)}

    def generate_osint_intel(self, parsed_number, formats):
        """Generate OSINT intelligence points."""
        intel = {
            "dorks": [],
            "social_hints": [],
            "breach_risk": "Unknown",
            "recommendations": []
        }

        number = formats["e164"].replace("+", "")
        national = formats["national"].replace(" ", "").replace("-", "")

        # Google Dorks
        intel["dorks"] = [
            f'intext:"{formats["e164"]}"',
            f'intext:"{formats["national"]}"',
            f'site:facebook.com "{formats["national"]}"',
            f'site:linkedin.com "{formats["national"]}"',
            f'site:twitter.com OR site:x.com "{formats["national"]}"',
            f'filetype:pdf "{formats["e164"]}"',
            f'"{formats["e164"]}" intext:password OR intext:login',
        ]

        # Social hints
        intel["social_hints"] = [
            f"WhatsApp: https://wa.me/{number}",
            f"Telegram: https://t.me/+{number}",
            f"Viber: Check via Viber lookup",
            f"Signal: Possible if registered",
        ]

        # Risk assessment
        intel["breach_risk"] = self._assess_risk(formats)

        # Recommendations
        intel["recommendations"] = [
            "Check haveibeenpwned.com for breach data",
            "Search public records and directories",
            "Verify via Truecaller API (if available)",
            "Check carrier portability records",
            "Cross-reference with social media footprints",
        ]

        return intel

    def _get_continent(self, country_code):
        """Map country to continent."""
        continents = {
            "US": "North America", "CA": "North America", "MX": "North America",
            "GB": "Europe", "DE": "Europe", "FR": "Europe", "IT": "Europe", "ES": "Europe",
            "RU": "Europe/Asia", "CN": "Asia", "JP": "Asia", "IN": "Asia", "KR": "Asia",
            "BR": "South America", "AR": "South America", "CO": "South America",
            "NG": "Africa", "ZA": "Africa", "KE": "Africa", "TZ": "Africa", "EG": "Africa",
            "AU": "Oceania", "NZ": "Oceania",
        }
        return continents.get(country_code, "Unknown")

    def _assess_risk(self, formats):
        """Basic risk assessment based on number patterns."""
        e164 = formats.get("e164", "")
        if len(e164) < 8:
            return "Invalid - Too Short"
        return "Medium - Publicly routable number"

    def full_investigation(self, phone_input, default_region="US"):
        """Run complete investigation pipeline."""
        result = {
            "timestamp": datetime.now().isoformat(),
            "input": phone_input,
            "status": "failed",
            "data": {}
        }

        parsed = self.parse_number(phone_input, default_region)

        if "error" in parsed or not parsed["valid"]:
            result["status"] = "invalid"
            result["error"] = parsed.get("error", "Invalid phone number")
            return result

        result["status"] = "success"
        result["data"]["formats"] = {
            "e164": parsed["e164"],
            "international": parsed["international"],
            "national": parsed["national"],
            "rfc3966": parsed["rfc3966"],
        }

        result["data"]["geolocation"] = self.get_geolocation(parsed["parsed"])
        result["data"]["carrier"] = self.get_carrier_info(parsed["parsed"])
        result["data"]["osint"] = self.generate_osint_intel(parsed["parsed"], result["data"]["formats"])

        self.history.append(result)
        self.current_result = result
        return result
