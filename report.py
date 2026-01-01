from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime
import os
import textwrap

def generate_report(results, analysis):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    reports_dir = os.path.join(base_dir, "reports")

    if not os.path.exists(reports_dir):
        os.mkdir(reports_dir)

    filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    file_path = os.path.join(reports_dir, filename)

    c = canvas.Canvas(file_path, pagesize=A4)

    width, height = A4
    y = height - 50

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "AI Web Security Analysis Report")
    y -= 30

    c.setFont("Helvetica", 10)
    c.drawString(50, y, f"Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    y -= 20
    c.drawString(50, y, "Purpose: Educational security assessment")
    y -= 30

    c.setFont("Helvetica-Bold", 13)
    c.drawString(50, y, "1. Technical Scan Results")
    y -= 20

    c.setFont("Helvetica", 10)
    for key, value in results.items():
        text = f"{key}: {value}"
        for line in textwrap.wrap(text, 90):
            if y < 60:
                c.showPage()
                y = height - 50
                c.setFont("Helvetica", 10)
            c.drawString(50, y, line)
            y -= 14
        y -= 6

    c.showPage()
    y = height - 50

    c.setFont("Helvetica-Bold", 13)
    c.drawString(50, y, "2. AI Security Analysis & Explanation")
    y -= 25

    c.setFont("Helvetica", 10)
    analysis_text = analysis.get("analysis", "")

    for line in analysis_text.split("\n"):
        line = line.strip()
        if not line:
            y -= 10
            continue

        if line.lower().startswith(("issue", "overall", "executive", "risk")):
            y -= 10
            c.setFont("Helvetica-Bold", 11)
            c.drawString(50, y, line)
            y -= 16
            c.setFont("Helvetica", 10)
            continue

        for wline in textwrap.wrap(line, 95):
            if y < 60:
                c.showPage()
                y = height - 50
                c.setFont("Helvetica", 10)
            c.drawString(50, y, wline)
            y -= 14

    c.showPage()
    y = height - 50

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Disclaimer")
    y -= 20

    c.setFont("Helvetica", 10)
    disclaimer = (
        "This report is generated for educational and awareness purposes only. "
        "It does not include exploitation steps and should not be considered "
        "a penetration testing report."
    )

    for line in textwrap.wrap(disclaimer, 95):
        c.drawString(50, y, line)
        y -= 14

    c.save()
    return file_path
