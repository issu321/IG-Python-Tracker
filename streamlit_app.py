#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║  IG-Python-Tracker v4.0.0-PRO                                  ║
║  Advanced Phone Number OSINT & Intelligence Gathering Suite  ║
║  Author: issu321                                               ║
║  GitHub: https://github.com/issu321                            ║
║  Repo: https://github.com/issu321/IG-Python-Tracker            ║
╚══════════════════════════════════════════════════════════════╝

ETHICAL USE NOTICE:
This tool is intended for authorized security assessments, penetration testing,
and legitimate information gathering only. Always obtain proper authorization.
"""

import streamlit as st
import json
from datetime import datetime
from config import APP_NAME, VERSION, AUTHOR, GITHUB_PROFILE, REPO_URL, TAGLINE, ETHICAL_NOTICE, UI_CONFIG
from modules.phone_tracker import PhoneTracker

# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title=f"{APP_NAME} v{VERSION}",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==================== CUSTOM CSS (single injection) ====================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap');

    .main {
        background-color: #0a0a0a;
        color: #e0e0e0;
        font-family: 'JetBrains Mono', monospace;
    }

    .stApp {
        background-color: #0a0a0a;
    }

    .stButton>button {
        background-color: #00ff88;
        color: #0f0f0f;
        border: none;
        border-radius: 4px;
        padding: 0.5rem 1.5rem;
        font-weight: bold;
        font-family: 'JetBrains Mono', monospace;
        transition: all 0.3s ease;
    }

    .stButton>button:hover {
        background-color: #00cc6a;
        transform: scale(1.05);
        box-shadow: 0 0 15px #00ff88;
    }

    .ethical-banner {
        background-color: #2a0a0a;
        border: 1px solid #ff4757;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
        color: #ff4757;
        font-size: 0.85rem;
        text-align: center;
    }

    .header-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: #00ff88;
        text-shadow: 0 0 10px #00ff8880;
        margin-bottom: 0.5rem;
    }

    .header-sub {
        color: #888;
        font-size: 1rem;
        margin-bottom: 2rem;
    }

    .github-badge {
        display: inline-block;
        background-color: #333;
        color: #fff;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.8rem;
        margin: 0.2rem;
        border: 1px solid #555;
    }

    .dork-box {
        background-color: #0f0f0f;
        border: 1px solid #333;
        border-radius: 4px;
        padding: 0.5rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.8rem;
        color: #00ff88;
        margin: 0.3rem 0;
    }

    .status-valid {
        color: #00ff88;
        font-weight: bold;
    }

    .status-invalid {
        color: #ff4757;
        font-weight: bold;
    }

    .footer {
        text-align: center;
        color: #555;
        font-size: 0.75rem;
        margin-top: 3rem;
        padding-top: 1rem;
        border-top: 1px solid #222;
    }

    ::-webkit-scrollbar {
        width: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #0a0a0a;
    }
    ::-webkit-scrollbar-thumb {
        background: #333;
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #00ff88;
    }

    /* Custom card styling via Streamlit containers */
    div[data-testid="stMetric"] {
        background-color: #1a1a1a;
        border: 1px solid #333;
        border-left: 4px solid #00ff88;
        border-radius: 8px;
        padding: 1rem;
    }

    div[data-testid="stMetric"] > div {
        color: #e0e0e0;
    }

    div[data-testid="stMetric"] label {
        color: #888 !important;
    }
</style>
""", unsafe_allow_html=True)

# ==================== SESSION STATE ====================
if "tracker" not in st.session_state:
    st.session_state.tracker = PhoneTracker()
if "history" not in st.session_state:
    st.session_state.history = []
if "last_result" not in st.session_state:
    st.session_state.last_result = None

# ==================== SIDEBAR ====================
with st.sidebar:
    st.markdown(f'<div class="header-title" style="font-size:1.5rem;">🕵️ {APP_NAME}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="header-sub">v{VERSION} | by <a href="{GITHUB_PROFILE}" target="_blank" style="color:#00ff88;text-decoration:none;">@{AUTHOR}</a></div>', unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio("📂 Navigation", [
        "🔍 Tracker",
        "📊 Intelligence Report",
        "🌐 OSINT Tools",
        "📜 History",
        "⚙️ Settings"
    ])

    st.markdown("---")

    st.markdown("### 📈 Session Stats")
    st.markdown(f"**Searches:** `{len(st.session_state.history)}`")
    st.markdown(f"**Valid:** `{sum(1 for h in st.session_state.history if h['status'] == 'success')}`")
    st.markdown(f"**Invalid:** `{sum(1 for h in st.session_state.history if h['status'] == 'invalid')}`")

    st.markdown("---")

    st.markdown(f"<div class='github-badge'>⭐ Star on GitHub</div>", unsafe_allow_html=True)
    st.markdown(f"<a href='{REPO_URL}' target='_blank' style='text-decoration:none;'><div class='github-badge'>🔗 {REPO_URL}</div></a>", unsafe_allow_html=True)

# ==================== MAIN CONTENT ====================

# Ethical Banner
st.markdown(f'<div class="ethical-banner">{ETHICAL_NOTICE}</div>', unsafe_allow_html=True)

# Header
st.markdown(f'<div class="header-title">🕵️ {APP_NAME}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="header-sub">{TAGLINE}</div>', unsafe_allow_html=True)

# ==================== TRACKER PAGE ====================
if page == "🔍 Tracker":
    st.markdown("---")

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("### 📱 Enter Target Phone Number")
        phone_input = st.text_input(
            "Phone Number",
            placeholder="+1 555 123 4567  or  +44 7700 900001",
            help="Enter phone number with country code for best results"
        )

        default_region = st.selectbox(
            "Default Region (if no country code)",
            ["US", "GB", "IN", "CA", "AU", "DE", "FR", "BR", "JP", "RU", "CN", "NG", "KE", "TZ", "OTHER"],
            index=0
        )

    with col2:
        st.markdown("### 🚀 Actions")
        track_btn = st.button("🔍 TRACK NUMBER", use_container_width=True)
        st.markdown("<br>", unsafe_allow_html=True)
        clear_btn = st.button("🗑️ CLEAR HISTORY", use_container_width=True)

    if clear_btn:
        st.session_state.history = []
        st.session_state.last_result = None
        st.rerun()

    if track_btn and phone_input:
        with st.spinner("🕵️ Running OSINT investigation..."):
            result = st.session_state.tracker.full_investigation(phone_input, default_region)
            st.session_state.last_result = result
            st.session_state.history.append(result)

        if result["status"] == "invalid":
            st.error(f"❌ **Investigation Failed:** {result.get('error', 'Unknown error')}")
        else:
            st.success("✅ **Investigation Complete!** Intelligence gathered successfully.")

    # Display Results
    if st.session_state.last_result and st.session_state.last_result["status"] == "success":
        data = st.session_state.last_result["data"]

        st.markdown("---")
        st.markdown("## 📋 Investigation Results")

        # Top Metrics using native st.metric()
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.metric(
                label="COUNTRY",
                value=data["geolocation"].get("country", "N/A"),
                delta=data["geolocation"].get("country_code", "N/A")
            )

        with m2:
            st.metric(
                label="CARRIER",
                value=data["carrier"].get("carrier", "Unknown")[:20],
                delta=data["carrier"].get("line_type", "N/A")
            )

        with m3:
            st.metric(
                label="CONTINENT",
                value=data["geolocation"].get("continent", "N/A"),
                delta="Region"
            )

        with m4:
            risk = data["osint"].get("breach_risk", "N/A")
            st.metric(
                label="RISK LEVEL",
                value=risk,
                delta="Assessment"
            )

        # Detailed Info
        st.markdown("---")
        c1, c2 = st.columns(2)

        with c1:
            st.markdown("### 📞 Number Formats")
            formats = data["formats"]
            fmt_text = f"""
**E.164:** `{formats.get("e164", "N/A")}`

**International:** `{formats.get("international", "N/A")}`

**National:** `{formats.get("national", "N/A")}`

**RFC3966:** `{formats.get("rfc3966", "N/A")}`
"""
            st.info(fmt_text)

            st.markdown("### 🌍 Geolocation Data")
            geo = data["geolocation"]
            geo_text = f"""
**Country:** {geo.get("country", "N/A")}

**Official Name:** {geo.get("official_name", "N/A")}

**Region:** {geo.get("region", "N/A")}

**Timezones:** {", ".join(geo.get("timezones", []))}

**Continent:** {geo.get("continent", "N/A")}
"""
            st.info(geo_text)

        with c2:
            st.markdown("### 📡 Carrier Intelligence")
            car = data["carrier"]
            car_text = f"""
**Carrier:** {car.get("carrier", "N/A")}

**Line Type:** {car.get("line_type", "N/A")}

**Mobile:** {"✅ Yes" if car.get("is_mobile") else "❌ No"}

**VoIP:** {"✅ Yes" if car.get("is_voip") else "❌ No"}

**Toll-Free:** {"✅ Yes" if car.get("is_toll_free") else "❌ No"}
"""
            st.info(car_text)

            st.markdown("### 🔗 Quick Links")
            e164_num = formats.get("e164", "").replace("+", "")
            st.markdown(f"📱 [WhatsApp](https://wa.me/{e164_num})")
            st.markdown(f"✈️ [Telegram](https://t.me/+{e164_num})")
            st.markdown(f"🔍 [Google Search](https://www.google.com/search?q={formats.get('e164', '')})")
            st.markdown(f"📖 [Truecaller](https://www.truecaller.com/search/{e164_num})")

        # Export
        st.markdown("---")
        st.markdown("### 💾 Export Intelligence")
        ec1, ec2 = st.columns(2)
        with ec1:
            json_data = json.dumps(st.session_state.last_result, indent=2)
            st.download_button(
                label="📥 Download JSON Report",
                data=json_data,
                file_name=f"intel_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json",
                use_container_width=True
            )
        with ec2:
            csv_data = f"Timestamp,Input,E164,Country,Carrier,LineType,Risk\n"
            csv_data += f"{st.session_state.last_result['timestamp']},{st.session_state.last_result['input']},{formats.get('e164')},{data['geolocation'].get('country')},{data['carrier'].get('carrier')},{data['carrier'].get('line_type')},{data['osint'].get('breach_risk')}"
            st.download_button(
                label="📥 Download CSV Summary",
                data=csv_data,
                file_name=f"intel_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True
            )

# ==================== INTELLIGENCE REPORT PAGE ====================
elif page == "📊 Intelligence Report":
    st.markdown("---")
    st.markdown("## 📊 Detailed Intelligence Report")

    if not st.session_state.last_result or st.session_state.last_result["status"] != "success":
        st.warning("⚠️ No successful investigation data available. Run a tracker search first.")
    else:
        data = st.session_state.last_result["data"]

        st.markdown("### 🔬 Raw Intelligence Data")
        st.json(st.session_state.last_result)

        st.markdown("### 🧬 Technical Analysis")
        tech_text = f"""
**Investigation ID:** `{st.session_state.last_result["timestamp"]}`

**Raw Input:** `{st.session_state.last_result["input"]}`

**Validation:** :green[PASSED]

**Processing Time:** `{datetime.now().isoformat()}`
"""
        st.info(tech_text)

# ==================== OSINT TOOLS PAGE ====================
elif page == "🌐 OSINT Tools":
    st.markdown("---")
    st.markdown("## 🌐 OSINT Arsenal")

    if not st.session_state.last_result or st.session_state.last_result["status"] != "success":
        st.info("ℹ️ Run a tracker search to populate OSINT tools with target data.")
        target_number = st.text_input("Or enter a number manually for OSINT generation:", placeholder="+1 555 123 4567")
        if target_number:
            temp_tracker = PhoneTracker()
            temp_result = temp_tracker.full_investigation(target_number)
            if temp_result["status"] == "success":
                osint_data = temp_result["data"]["osint"]
            else:
                st.error("Invalid number for OSINT generation")
                osint_data = None
        else:
            osint_data = None
    else:
        osint_data = st.session_state.last_result["data"]["osint"]
        target_number = st.session_state.last_result["data"]["formats"]["e164"]

    if osint_data:
        st.markdown("### 🔎 Google Dorks")
        st.markdown("*Click to copy dork queries for manual investigation:*")
        for i, dork in enumerate(osint_data.get("dorks", [])):
            st.code(dork, language="text")

        st.markdown("### 📱 Social Media Footprint")
        for hint in osint_data.get("social_hints", []):
            st.markdown(f"- {hint}")

        st.markdown("### 🛡️ Recommendations")
        for rec in osint_data.get("recommendations", []):
            st.markdown(f"- {rec}")

        st.markdown("### 🗺️ Manual Search URLs")
        if target_number:
            e164 = target_number.replace("+", "")
            urls = {
                "Facebook": f"https://www.facebook.com/search/top?q={target_number}",
                "LinkedIn": f"https://www.linkedin.com/search/results/all/?keywords={target_number}",
                "Twitter/X": f"https://x.com/search?q={target_number}",
                "Instagram": f"https://www.google.com/search?q=site:instagram.com+%22{target_number}%22",
                "TikTok": f"https://www.google.com/search?q=site:tiktok.com+%22{target_number}%22",
                "HaveIBeenPwned": "https://haveibeenpwned.com/",
                "Truecaller": f"https://www.truecaller.com/search/{e164}",
                "NumLookup": "https://www.numlookup.com/",
                "Whitepages": f"https://www.whitepages.com/phone/{e164}",
            }

            for name, url in urls.items():
                st.markdown(f"🔗 [{name}]({url})")

# ==================== HISTORY PAGE ====================
elif page == "📜 History":
    st.markdown("---")
    st.markdown("## 📜 Investigation History")

    if not st.session_state.history:
        st.info("ℹ️ No investigations recorded yet.")
    else:
        for idx, entry in enumerate(reversed(st.session_state.history)):
            status_icon = "✅" if entry["status"] == "success" else "❌"
            with st.expander(f"{status_icon} Investigation #{len(st.session_state.history) - idx} | {entry['input']} | {entry['timestamp'][:19]}"):
                if entry["status"] == "success":
                    st.json(entry)
                else:
                    st.error(f"Failed: {entry.get('error', 'Unknown')}")

        if st.button("🗑️ Clear All History"):
            st.session_state.history = []
            st.session_state.last_result = None
            st.rerun()

# ==================== SETTINGS PAGE ====================
elif page == "⚙️ Settings":
    st.markdown("---")
    st.markdown("## ⚙️ Configuration")

    st.markdown("### 🎨 UI Settings")
    settings_text = f"""
**App Name:** {APP_NAME}

**Version:** {VERSION}

**Author:** [@{AUTHOR}]({GITHUB_PROFILE})

**Repository:** [{REPO_URL}]({REPO_URL})

**Theme:** Dark Mode (Default)

**Font:** JetBrains Mono
"""
    st.info(settings_text)

    st.markdown("### 📚 About")
    about_text = f"""
**{APP_NAME}** is an advanced phone number OSINT and intelligence gathering suite 
built for ethical hackers, penetration testers, and security researchers.

**Features:**
- Multi-format phone number parsing & validation
- Country, carrier, and geolocation extraction
- Google Dork generation for manual OSINT
- Social media footprint hints
- Risk assessment & reporting
- Export to JSON/CSV

**License:** MIT

**Support:** [GitHub Issues]({REPO_URL}/issues)
"""
    st.info(about_text)

# ==================== FOOTER ====================
st.markdown(f"""
<div class="footer">
    {APP_NAME} v{VERSION} | Built by <a href="{GITHUB_PROFILE}" target="_blank" style="color:#00ff88;">@{AUTHOR}</a> | 
    <a href="{REPO_URL}" target="_blank" style="color:#00ff88;">GitHub Repository</a><br>
    For authorized security testing only. Use responsibly.
</div>
""", unsafe_allow_html=True)
