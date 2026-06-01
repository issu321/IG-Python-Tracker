# 🕵️ IG-Python-Tracker v4.0.0-PRO

> **Advanced Phone Number OSINT & Intelligence Gathering Suite**  
> Built for ethical hackers, penetration testers, and security researchers.

[![Author](https://img.shields.io/badge/Author-issu321-blue?style=flat-square&logo=github)](https://github.com/issu321)
[![Repo](https://img.shields.io/badge/Repository-IG--Python--Tracker-green?style=flat-square&logo=github)](https://github.com/issu321/IG-Python-Tracker)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)](https://python.org)

---

## ⚠️ Ethical Use Notice

**This tool is designed for authorized security assessments, penetration testing, and legitimate information gathering only.**  
Always ensure you have **proper written authorization** before investigating any phone number.  
Misuse of this tool for stalking, harassment, or unauthorized surveillance is strictly prohibited and may violate local laws.

---

## 🚀 Features

| Feature | Description |
|---------|-------------|
| 📞 **Multi-Format Parsing** | E.164, International, National, RFC3966 formats |
| 🌍 **Geolocation Intel** | Country, region, timezone, continent extraction |
| 📡 **Carrier Detection** | Network operator, line type (Mobile/VoIP/Landline) |
| 🔍 **OSINT Dork Generation** | Pre-built Google dorks for manual investigation |
| 📱 **Social Footprint** | WhatsApp, Telegram, and social media lookup hints |
| 🛡️ **Risk Assessment** | Basic threat and exposure evaluation |
| 💾 **Export Reports** | JSON and CSV export for documentation |
| 📜 **Session History** | Persistent investigation log within session |
| 🎨 **Dark Mode UI** | Hacker-themed Streamlit interface |

---

## 📦 Installation

### Linux / macOS

```bash
git clone https://github.com/issu321/IG-Python-Tracker.git
cd IG-Python-Tracker
chmod +x install.sh
./install.sh
```

Then start the app:
```bash
./start.sh
```

### Windows

```cmd
git clone https://github.com/issu321/IG-Python-Tracker.git
cd IG-Python-Tracker
install.bat
```

Then start the app:
```cmd
start.bat
```

### Manual Installation

```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

---

## 📁 Project Structure

```
IG-Python-Tracker/
├── app.py                  # Main Streamlit application
├── config.py               # App configuration & branding
├── requirements.txt        # Python dependencies
├── install.sh              # Linux/macOS installer
├── install.bat             # Windows installer
├── start.sh                # Linux/macOS launcher
├── start.bat               # Windows launcher
├── modules/
│   ├── __init__.py
│   └── phone_tracker.py    # Core tracking engine
└── README.md
```

---

## 🖥️ Usage

1. **Launch** the application using `start.sh` or `start.bat`
2. **Enter** a phone number in the tracker panel (with country code for best results)
3. **Review** the intelligence cards showing country, carrier, and risk level
4. **Navigate** to the **OSINT Tools** tab for Google dorks and manual search links
5. **Export** results as JSON or CSV for your penetration test report

---

## 🧪 Sample Numbers for Testing

| Number | Expected Country |
|--------|-----------------|
| `+1 650 253 0000` | United States 🇺🇸 |
| `+44 20 7946 0958` | United Kingdom 🇬🇧 |
| `+91 98765 43210` | India 🇮🇳 |
| `+49 151 12345678` | Germany 🇩🇪 |
| `+255 757 294 146` | Tanzania 🇹🇿 |

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **Core:** `phonenumbers`, `pycountry`, `phonenumberslite`
- **OSINT:** BeautifulSoup, Requests (extensible)
- **Export:** JSON, CSV, ReportLab (PDF ready)
- **Styling:** Custom CSS with JetBrains Mono

---

## 🤝 Contributing

Contributions are welcome! Please open an issue or pull request at the repository.

1. Fork the repo: `https://github.com/issu321/IG-Python-Tracker`
2. Create your feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📜 License

This project is licensed under the **MIT License**.

---

## 👤 Author

**issu321**

- GitHub: [@issu321](https://github.com/issu321)
- Repository: [IG-Python-Tracker](https://github.com/issu321/IG-Python-Tracker)

---

<div align="center">
  <sub>Built with 💻 for the ethical hacking community.</sub>
</div>
