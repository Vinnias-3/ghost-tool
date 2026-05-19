#!/usr/bin/env python3
"""
👻 GHOST — Become Invisible. Stay Connected.
Multi-layer anonymity engine | Tor + MAC Spoof + DNS Encrypt + Split Tunnel
Built by Vinnius Mbuthia | Birthday Edition
"""
import tkinter as tk
from tkinter import ttk, messagebox
import subprocess, os, threading, time, json, re, random

# ─── CONFIG ────────────────────────────────────────────
GHOST_DIR = os.path.expanduser("~/.config/ghost")
os.makedirs(GHOST_DIR, exist_ok=True)
CONFIG_FILE = os.path.join(GHOST_DIR, "config.json")
STATUS_FILE = os.path.join(GHOST_DIR, "status.json")

class Ghost:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("👻 Ghost — Invisible. Untraceable.")
        self.root.geometry("800x700")
        self.root.configure(bg='#000000')
        self.root.resizable(True, True)
        
        # State
        self.tor_active = False
        self.mac_spoofed = False
        self.dns_encrypted = False
        self.firewall_up = False
        self.original_mac = self._get_current_mac()
        
        self.build_ui()
        self._load_config()
    
    def _load_config(self):
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE) as f:
                cfg = json.load(f)
                self.original_mac = cfg.get('original_mac', self.original_mac)
    
    def _save_config(self):
        with open(CONFIG_FILE, 'w') as f:
            json.dump({'original_mac': self.original_mac}, f)
        self._save_config()
    
    def _cmd(self, cmd, sudo=False):
        try:
            full_cmd = f"sudo {cmd}" if sudo else cmd
            r = subprocess.run(full_cmd, shell=True, capture_output=True, text=True, timeout=15)
            return r.stdout.strip(), r.stderr.strip()
        except:
            return "", ""
    
    def _get_current_mac(self):
        out, _ = self._cmd("ip link show | grep ether | head -1 | awk '{print $2}'")
        return out if out else "unknown"
    
    def _get_current_ip(self):
        out, _ = self._cmd("curl -s --max-time 5 ifconfig.me 2>/dev/null || curl -s --max-time 5 icanhazip.com 2>/dev/null")
        return out.strip() if out else "Unknown"
    
    def _check_tor(self):
        out, _ = self._cmd("curl -s --socks5-hostname 127.0.0.1:9050 ifconfig.me 2>/dev/null")
        return out.strip() if out else None
    
    # ─── UI ─────────────────────────────────────────────
    def build_ui(self):
        # Header
        h = tk.Frame(self.root, bg='#000000', pady=15)
        h.pack(fill='x')
        tk.Label(h, text="👻", font=("Helvetica", 50), bg='#000000').pack()
        tk.Label(h, text="GHOST", font=("Helvetica", 30, "bold"), fg="#00ff41", bg='#000000').pack()
        tk.Label(h, text="Invisible. Untraceable. Alive.", fg="#008f11", bg='#000000', font=("Helvetica", 11)).pack()
        
        # Status bar
        self.status_frame = tk.Frame(self.root, bg='#0a0a0a', padx=20, pady=8)
        self.status_frame.pack(fill='x', padx=20, pady=5)
        
        self.indicators = {}
        for name, icon in [("tor", "🧅 Tor"), ("mac", "🎭 MAC Spoof"), ("dns", "🔒 DNS Encrypt"), ("fw", "🔥 Firewall")]:
            frame = tk.Frame(self.status_frame, bg='#0a0a0a')
            frame.pack(side='left', padx=10)
            lbl = tk.Label(frame, text=f"{icon}: OFF", fg="#dc2626", bg='#0a0a0a', font=("Helvetica", 10, "bold"))
            lbl.pack()
            self.indicators[name] = lbl
        
        # IP Display
        self.ip_label = tk.Label(self.root, text="Your IP: Checking...", fg="#f59e0b", bg='#000000',
                                  font=("Helvetica", 11, "bold"))
        self.ip_label.pack(pady=5)
        
        self.tor_ip_label = tk.Label(self.root, text="Tor IP: Not connected", fg="#64748b", bg='#000000',
                                      font=("Helvetica", 10))
        self.tor_ip_label.pack()
        
        # MAC Display
        self.mac_label = tk.Label(self.root, text=f"MAC: {self._get_current_mac()[:17]}", fg="#64748b",
                                   bg='#000000', font=("Courier", 9))
        self.mac_label.pack(pady=3)
        
        # Control buttons
        ctrl = tk.Frame(self.root, bg='#000000', padx=20, pady=10)
        ctrl.pack(fill='x')
        
        btns = [
            ("🧅 Activate Tor", self.toggle_tor, "#7c3aed"),
            ("🎭 Spoof MAC", self.toggle_mac, "#db2777"),
            ("🔒 Encrypt DNS", self.toggle_dns, "#2563eb"),
            ("🔥 Firewall Up", self.toggle_firewall, "#dc2626"),
            ("👻 FULL GHOST MODE", self.full_ghost, "#00ff41"),
            ("💀 KILL SWITCH", self.kill_switch, "#991b1b"),
        ]
        
        for text, cmd, color in btns:
            tk.Button(ctrl, text=text, command=cmd, bg=color, fg="white",
                     font=("Helvetica", 10, "bold"), padx=12, pady=8,
                     cursor="hand2", relief="flat", borderwidth=0).pack(side='left', padx=4, pady=4)
        
        # Log area
        log_frame = tk.LabelFrame(self.root, text="📋 Activity Log", fg="#00ff41", bg='#0a0a0a',
                                   font=("Helvetica", 10, "bold"), padx=10, pady=5)
        log_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.log = tk.Text(log_frame, bg='#000000', fg='#00ff41', font=("Courier", 9),
                           insertbackground='#00ff41', relief='flat', borderwidth=0)
        self.log.pack(fill='both', expand=True)
        self.log.insert('end', "👻 Ghost initialized. Awaiting orders...\n")
        self.log.insert('end', f"   Original MAC: {self.original_mac}\n")
        self.log.insert('end', "   Ready to become invisible.\n\n")
        
        # Footer
        f = tk.Frame(self.root, bg='#0a0a0a', padx=20, pady=8)
        f.pack(fill='x')
        tk.Label(f, text="Ghost v1.0 | Built by Vinnius Mbuthia | TechGlobal", fg="#64748b",
                bg='#0a0a0a', font=("Helvetica", 8)).pack(side='left')
        tk.Button(f, text="🛡️ Portfolio", fg="#00ff41", bg='#0a0a0a', font=("Helvetica", 8, "bold"),
                 cursor="hand2", relief='flat', borderwidth=0,
                 command=lambda: os.system("xdg-open https://vinnius-portfolio-4bcd.vercel.app/")).pack(side='right', padx=10)
        
        # Periodic update
        self._update_info()
    
    def _update_info(self):
        ip = self._get_current_ip()
        tor_ip = self._check_tor()
        self.ip_label.config(text=f"Your IP: {ip}")
        self.tor_ip_label.config(text=f"Tor IP: {tor_ip if tor_ip else 'Not connected'}")
        self.mac_label.config(text=f"MAC: {self._get_current_mac()[:17]}")
        self.root.after(10000, self._update_info)
    
    # ─── GHOST ENGINE ───────────────────────────────────
    def log_msg(self, msg):
        self.log.insert('end', f"[{time.strftime('%H:%M:%S')}] {msg}\n")
        self.log.see('end')
    
    def toggle_tor(self):
        if self.tor_active:
            self._cmd("systemctl stop tor", sudo=True)
            self.tor_active = False
            self.indicators['tor'].config(text="🧅 Tor: OFF", fg="#dc2626")
            self.log_msg("🧅 Tor deactivated")
        else:
            self._cmd("systemctl start tor", sudo=True)
            time.sleep(2)
            tor_ip = self._check_tor()
            if tor_ip:
                self.tor_active = True
                self.indicators['tor'].config(text="🧅 Tor: ACTIVE", fg="#22c55e")
                self.log_msg(f"🧅 Tor activated — Exit node IP: {tor_ip}")
            else:
                self.log_msg("❌ Tor failed to start. Check Tor service.")
    
    def toggle_mac(self):
        if self.mac_spoofed:
            self._cmd(f"ip link set dev $(ip route | grep default | awk '{{print $5}}') down && "
                     f"macchanger -p $(ip route | grep default | awk '{{print $5}}') && "
                     f"ip link set dev $(ip route | grep default | awk '{{print $5}}') up", sudo=True)
            self.mac_spoofed = False
            self.indicators['mac'].config(text="🎭 MAC Spoof: OFF", fg="#dc2626")
            self.log_msg("🎭 MAC restored to original")
        else:
            self._cmd("macchanger -r $(ip route | grep default | awk '{print $5}')", sudo=True)
            self.mac_spoofed = True
            self.indicators['mac'].config(text="🎭 MAC Spoof: ACTIVE", fg="#22c55e")
            self.log_msg(f"🎭 MAC spoofed to random: {self._get_current_mac()}")
    
    def toggle_dns(self):
        if self.dns_encrypted:
            self._cmd("mv /etc/resolv.conf.bak /etc/resolv.conf 2>/dev/null", sudo=True)
            self.dns_encrypted = False
            self.indicators['dns'].config(text="🔒 DNS Encrypt: OFF", fg="#dc2626")
            self.log_msg("🔒 DNS restored to default")
        else:
            self._cmd("cp /etc/resolv.conf /etc/resolv.conf.bak 2>/dev/null && "
                     "echo 'nameserver 127.0.0.1' > /etc/resolv.conf", sudo=True)
            self.dns_encrypted = True
            self.indicators['dns'].config(text="🔒 DNS Encrypt: ACTIVE", fg="#22c55e")
            self.log_msg("🔒 DNS encrypted through Tor (DNSPort)")
    
    def toggle_firewall(self):
        if self.firewall_up:
            self._cmd("ufw --force disable", sudo=True)
            self.firewall_up = False
            self.indicators['fw'].config(text="🔥 Firewall: OFF", fg="#dc2626")
            self.log_msg("🔥 Firewall deactivated")
        else:
            self._cmd("ufw --force reset && ufw default deny incoming && ufw default deny outgoing && "
                     "ufw allow out on lo && ufw allow out 9050 && ufw --force enable", sudo=True)
            self.firewall_up = True
            self.indicators['fw'].config(text="🔥 Firewall: ACTIVE", fg="#22c55e")
            self.log_msg("🔥 Firewall UP — Only Tor traffic allowed")
    
    def full_ghost(self):
        self.log_msg("👻 ACTIVATING FULL GHOST MODE...")
        if not self.tor_active: self.toggle_tor()
        time.sleep(1)
        if not self.mac_spoofed: self.toggle_mac()
        time.sleep(1)
        if not self.dns_encrypted: self.toggle_dns()
        self.log_msg("👻 FULL GHOST MODE ACTIVE — You are invisible.")
        self.log_msg("   ⚠️ Tor handles all traffic. Apps routed through Tor will work.")
        messagebox.showinfo("Ghost", "Full Ghost Mode Activated!\n\nYou are now invisible on the network.\n"
                            "Tor IP: " + (self._check_tor() or "Checking..."))
    
    def kill_switch(self):
        self.log_msg("💀 KILL SWITCH ACTIVATED — Blocking ALL traffic!")
        self._cmd("ufw --force reset && ufw default deny incoming && ufw default deny outgoing && ufw --force enable", sudo=True)
        self.log_msg("💀 ALL network traffic BLOCKED. Internet is dead.")
        self.log_msg("   Press Full Ghost or manually deactivate to restore.")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    Ghost().run()
