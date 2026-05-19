# 👻 Ghost — Become Invisible. Stay Connected.

Multi-layer anonymity engine built by **Vinnius Mbuthia**. Tor routing + MAC address spoofing + DNS encryption + split tunneling — all controlled through a sleek tkinter GUI.

## Features
- 🧅 **Tor Routing** — Route traffic through Tor network
- 🎭 **MAC Address Spoofing** — Randomize your hardware identity
- 🔐 **DNS Encryption** — Prevent DNS leaks
- 🛡️ **Firewall Management** — Control incoming/outgoing traffic
- 🔀 **Split Tunnel** — Route some apps through VPN, others direct
- 🖥️ **Tkinter GUI** — Dark-themed professional interface
- 💾 **Persistent Config** — Saves settings to `~/.config/ghost/`

## Requirements
- Python 3.6+
- Linux-based OS (Parrot OS, Kali, Ubuntu, Debian)
- tor package
- macchanger
- sudo privileges

## Quick Install
```bash
# Clone the repo
git clone https://github.com/Vinnias-3/ghost-tool.git
cd ghost-tool

# Install system dependencies
sudo apt install tor macchanger -y

# Create virtual environment (optional)
python3 -m venv venv
source venv/bin/activate

# Run Ghost
python3 ghost.py
Usage
Launch the app: python3 ghost.py

Toggle Tor to route traffic anonymously

Spoof MAC address to hide hardware identity

Enable DNS encryption for leak protection

Configure split tunneling per application

Project Structure
text
ghost-tool/
├── ghost.py      # Main application (tkinter GUI + anonymity engine)
└── venv/         # Python virtual environment
Warning
This tool is for educational and privacy protection purposes only. Use responsibly and in compliance with local laws.

Author
Vinnius Mbuthia

GitHub: Vinnias-3

Portfolio: vinnius-portfolio-4bcd.vercel.app

Email: techglobal824@gmail.com

License
MIT — Free to use, modify, and distribute.
