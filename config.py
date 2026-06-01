"""
IG-Python-Tracker Configuration
Author: issu321
GitHub: https://github.com/issu321
Repo: https://github.com/issu321/IG-Python-Tracker
"""

APP_NAME = "IG-Python-Tracker"
VERSION = "4.0.0-PRO"
AUTHOR = "issu321"
GITHUB_PROFILE = "https://github.com/issu321"
REPO_URL = "https://github.com/issu321/IG-Python-Tracker"
TAGLINE = "Advanced Phone Number OSINT & Intelligence Gathering Suite"

# Ethical Usage Banner
ETHICAL_NOTICE = """
⚠️ ETHICAL USE ONLY ⚠️
This tool is designed for authorized security assessments, 
penetration testing, and legitimate information gathering.
Always ensure you have proper authorization before investigating 
any phone number. Misuse of this tool is strictly prohibited.
"""

# API Endpoints (Free tier compatible)
API_CONFIG = {
    "numverify_fallback": True,
    "enable_geolocation": True,
    "enable_carrier_lookup": True,
    "enable_breach_check": True,
}

# UI Configuration
UI_CONFIG = {
    "primary_color": "#00ff88",
    "secondary_color": "#0f0f0f",
    "accent_color": "#ff4757",
    "bg_color": "#0a0a0a",
    "card_bg": "#1a1a1a",
    "font": "monospace",
}

# Country code mappings for advanced lookup
COUNTRY_METADATA = {
    "US": {"flag": "🇺🇸", "timezone": "America/New_York", "currency": "USD"},
    "GB": {"flag": "🇬🇧", "timezone": "Europe/London", "currency": "GBP"},
    "IN": {"flag": "🇮🇳", "timezone": "Asia/Kolkata", "currency": "INR"},
    "CA": {"flag": "🇨🇦", "timezone": "America/Toronto", "currency": "CAD"},
    "AU": {"flag": "🇦🇺", "timezone": "Australia/Sydney", "currency": "AUD"},
    "DE": {"flag": "🇩🇪", "timezone": "Europe/Berlin", "currency": "EUR"},
    "FR": {"flag": "🇫🇷", "timezone": "Europe/Paris", "currency": "EUR"},
    "BR": {"flag": "🇧🇷", "timezone": "America/Sao_Paulo", "currency": "BRL"},
    "JP": {"flag": "🇯🇵", "timezone": "Asia/Tokyo", "currency": "JPY"},
    "RU": {"flag": "🇷🇺", "timezone": "Europe/Moscow", "currency": "RUB"},
    "CN": {"flag": "🇨🇳", "timezone": "Asia/Shanghai", "currency": "CNY"},
    "NG": {"flag": "🇳🇬", "timezone": "Africa/Lagos", "currency": "NGN"},
    "ZA": {"flag": "🇿🇦", "timezone": "Africa/Johannesburg", "currency": "ZAR"},
    "KE": {"flag": "🇰🇪", "timezone": "Africa/Nairobi", "currency": "KES"},
    "TZ": {"flag": "🇹🇿", "timezone": "Africa/Dar_es_Salaam", "currency": "TZS"},
}
