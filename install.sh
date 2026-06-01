#!/bin/bash
# ╔══════════════════════════════════════════════════════════════╗
# ║  IG-Python-Tracker Installer (Linux/macOS)                   ║
# ║  Author: issu321 | https://github.com/issu321               ║
# ║  Repo: https://github.com/issu321/IG-Python-Tracker       ║
# ╚══════════════════════════════════════════════════════════════╝

set -e

APP_NAME="IG-Python-Tracker"
AUTHOR="issu321"
REPO="https://github.com/issu321/IG-Python-Tracker"

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║  🕵️  $APP_NAME Installer v4.0.0-PRO                        ║"
echo "║  Advanced Phone Number OSINT Suite                         ║"
echo "║  By: $AUTHOR | $REPO                                        ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# Detect OS
OS="$(uname -s)"
if [ "$OS" == "Linux" ]; then
    DISTRO=$(cat /etc/os-release 2>/dev/null | grep "^ID=" | cut -d= -f2 | tr -d '"' || echo "unknown")
    echo "[+] Detected OS: Linux ($DISTRO)"
elif [ "$OS" == "Darwin" ]; then
    echo "[+] Detected OS: macOS"
else
    echo "[!] Unknown OS: $OS"
    echo "[*] Attempting generic installation..."
fi


# Upgrade pip
echo "[+] Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "[+] Installing dependencies..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
else
    echo "[!] requirements.txt not found! Installing core packages..."
    pip install streamlit phonenumbers pycountry requests beautifulsoup4 lxml Pillow qrcode reportlab pandas folium geopy timezonefinder pytz
fi

# Make app executable
chmod +x app.py 2>/dev/null || true

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║  ✅ Installation Complete!                                  ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""
echo ""
echo "⚠️  ETHICAL USE ONLY: This tool is for authorized security testing.(Launching...)"
python3 -m streamlit run streamlit_app.py
echo ""
