"""
Revelo - view the passwords of Wi-Fi networks saved on THIS Windows PC.

It runs the same commands you'd type in cmd:
    netsh wlan show profiles
    netsh wlan show profile name="<SSID>" key=clear
and shows the result in a simple window. Nothing leaves your computer.

Run:      python revelo.py
Build:    pip install pyinstaller
          pyinstaller --onefile --noconsole --name Revelo revelo.py
"""

import re
import subprocess
import sys
import threading
import tkinter as tk
from tkinter import ttk, messagebox

CREATE_NO_WINDOW = 0x08000000  # stops a cmd window from flashing on screen


def run_netsh(*args):
    """Run a netsh command and return its text output."""
    result = subprocess.run(
        ["netsh", *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore",
        creationflags=CREATE_NO_WINDOW if sys.platform == "win32" else 0,
    )
    return result.stdout


def get_profiles():
    out = run_netsh("wlan", "show", "profiles")
    names = re.findall(r"^\s*(?:All User Profile|User Profile)\s*:\s*(.+?)\s*$", out, re.M)
    # keep order, drop duplicates
    return list(dict.fromkeys(names))


def get_profile_details(name):
    """Return (password, security) for one saved network."""
    out = run_netsh("wlan", "show", "profile", f"name={name}", "key=clear")
    pw = re.search(r"^\s*Key Content\s*:\s*(.*?)\s*$", out, re.M)
    auth = re.search(r"^\s*Authentication\s*:\s*(.*?)\s*$", out, re.M)
    password = pw.group(1) if pw else ""
    security = auth.group(1) if auth else ""
    return password, security


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Revelo")
        self.geometry("720x460")
        self.minsize(560, 360)
        self.all_rows = []  # (ssid, password, security)
        self.reveal = tk.BooleanVar(value=True)
        self.search = tk.StringVar()
        self.search.trace_add("write", lambda *_: self.render())
        self.build_ui()
        self.refresh()

    def build_ui(self):
        pad = {"padx": 12, "pady": 6}

        top = ttk.Frame(self)
        top.pack(fill="x", **pad)
        ttk.Label(top, text="Revelo — saved Wi-Fi networks", font=("Segoe UI", 14, "bold")).pack(side="left")
        ttk.Button(top, text="Refresh", command=self.refresh).pack(side="right")

        bar = ttk.Frame(self)
        bar.pack(fill="x", **pad)
        ttk.Entry(bar, textvariable=self.search).pack(side="left", fill="x", expand=True)
        ttk.Checkbutton(
            bar, text="Show passwords", variable=self.reveal, command=self.render
        ).pack(side="left", padx=(10, 0))

        cols = ("ssid", "password", "security")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", selectmode="browse")
        self.tree.heading("ssid", text="Network")
        self.tree.heading("password", text="Password")
        self.tree.heading("security", text="Security")
        self.tree.column("ssid", width=240)
        self.tree.column("password", width=250)
        self.tree.column("security", width=140)
        self.tree.pack(fill="both", expand=True, padx=12, pady=6)
        self.tree.bind("<Double-1>", lambda e: self.copy_password())

        bottom = ttk.Frame(self)
        bottom.pack(fill="x", **pad)
        self.status = ttk.Label(bottom, text="")
        self.status.pack(side="left")
        ttk.Button(bottom, text="Copy password", command=self.copy_password).pack(side="right")

    def refresh(self):
        self.status.config(text="Reading saved networks...")
        self.tree.delete(*self.tree.get_children())
        threading.Thread(target=self.load, daemon=True).start()

    def load(self):
        try:
            rows = []
            for name in get_profiles():
                password, security = get_profile_details(name)
                rows.append((name, password, security))
            self.after(0, self.loaded, rows)
        except FileNotFoundError:
            self.after(0, lambda: messagebox.showerror(
                "Not supported", "netsh was not found. This app works on Windows only."))

    def loaded(self, rows):
        self.all_rows = sorted(rows, key=lambda r: r[0].lower())
        self.render()

    def render(self):
        self.tree.delete(*self.tree.get_children())
        q = self.search.get().strip().lower()
        shown = 0
        for ssid, pw, sec in self.all_rows:
            if q and q not in ssid.lower():
                continue
            if not pw:
                text = "(open network / no password)"
            else:
                text = pw if self.reveal.get() else "\u2022" * 10
            self.tree.insert("", "end", values=(ssid, text, sec), tags=(pw,))
            shown += 1
        self.status.config(text=f"{shown} network(s). Double-click a row to copy its password.")

    def copy_password(self):
        sel = self.tree.selection()
        if not sel:
            return
        ssid = self.tree.item(sel[0], "values")[0]
        pw = next((p for s, p, _ in self.all_rows if s == ssid), "")
        if not pw:
            self.status.config(text=f"'{ssid}' has no saved password.")
            return
        self.clipboard_clear()
        self.clipboard_append(pw)
        self.status.config(text=f"Password for '{ssid}' copied.")


if __name__ == "__main__":
    App().mainloop()
