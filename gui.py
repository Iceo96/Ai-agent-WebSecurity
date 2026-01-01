import tkinter as tk
from tkinter import messagebox
import threading
import os
import platform
import subprocess

from planner import plan
from tools.web_scan import scan_website
from tools.headers import scan_headers
from tools.port_scan import scan_ports
from analyst import analyze
from memory import save_memory
from report import generate_report

LAST_REPORT_PATH = None


def open_pdf():
    global LAST_REPORT_PATH

    if not LAST_REPORT_PATH or not os.path.exists(LAST_REPORT_PATH):
        messagebox.showwarning("No Report", "No PDF report found.")
        return

    try:
        if platform.system() == "Windows":
            os.startfile(LAST_REPORT_PATH)
        elif platform.system() == "Darwin":
            subprocess.call(["open", LAST_REPORT_PATH])
        else:
            subprocess.call(["xdg-open", LAST_REPORT_PATH])
    except Exception as e:
        messagebox.showerror("Error", str(e))


def run_agent(url, goal):
    global LAST_REPORT_PATH
    try:
        status_label.config(text="🔍 Analyzing website... please wait")

        decisions = plan(goal)
        results = {}

        if decisions.get("scan_web"):
            results["web"] = scan_website(url)

        if decisions.get("scan_headers"):
            results["headers"] = scan_headers(url)

        if decisions.get("scan_ports"):
            results["ports"] = scan_ports(url)

        analysis = analyze(results)
        save_memory(goal, decisions, analysis)

        LAST_REPORT_PATH = generate_report(results, analysis)

        status_label.config(text="✅ Analysis completed successfully")
        open_pdf_btn.config(state=tk.NORMAL)

    except Exception as e:
        status_label.config(text="❌ Error occurred")
        messagebox.showerror("Error", str(e))


def start_analysis():
    url = url_entry.get().strip()
    goal = goal_entry.get("1.0", tk.END).strip()

    if not url or not goal:
        messagebox.showwarning("Input Error", "Please enter both URL and Goal.")
        return

    open_pdf_btn.config(state=tk.DISABLED)
    threading.Thread(target=run_agent, args=(url, goal)).start()


# ================= GUI =================
root = tk.Tk()
root.title("AI Web Security Agent")
root.geometry("520x420")
root.configure(bg="#f4f6f7")

FONT_TITLE = ("Segoe UI", 16, "bold")
FONT_LABEL = ("Segoe UI", 11)
FONT_BTN = ("Segoe UI", 12, "bold")


# ===== Title =====
tk.Label(
    root,
    text="AI Web Security Agent",
    font=FONT_TITLE,
    bg="#f4f6f7",
    fg="#2c3e50"
).pack(pady=10)

# ===== URL =====
tk.Label(root, text="Website URL", font=FONT_LABEL, bg="#f4f6f7").pack()
url_entry = tk.Entry(root, width=60)
url_entry.pack(pady=5)

# ===== Goal =====
tk.Label(root, text="Analysis Goal", font=FONT_LABEL, bg="#f4f6f7").pack()
goal_entry = tk.Text(root, height=5, width=60)
goal_entry.pack(pady=5)

# ===== Buttons =====
btn_frame = tk.Frame(root, bg="#f4f6f7")
btn_frame.pack(pady=15)

analyze_btn = tk.Button(
    btn_frame,
    text="ANALYZE WEBSITE",
    command=start_analysis,
    bg="#27ae60",
    fg="white",
    activebackground="#1e8449",
    activeforeground="white",
    font=FONT_BTN,
    width=20,
    height=2,
    relief="flat"
)

analyze_btn.grid(row=0, column=0, padx=10)

open_pdf_btn = tk.Button(
    btn_frame,
    text="OPEN PDF REPORT",
    command=open_pdf,
    bg="#1f4fd8",
    fg="white",
    activebackground="#163fa3",
    activeforeground="white",
    font=("Segoe UI", 12, "bold"),
    width=20,
    height=2,
    relief="raised",
    bd=2,
    state=tk.DISABLED
)


open_pdf_btn.grid(row=0, column=1, padx=10)

# ===== Status =====
status_label = tk.Label(
    root,
    text="Ready",
    bg="#f4f6f7",
    fg="#555",
    font=("Segoe UI", 9)
)
status_label.pack(pady=10)

root.mainloop()
