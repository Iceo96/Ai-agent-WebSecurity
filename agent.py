from planner import plan
from tools.web_scan import scan_website
from tools.headers import scan_headers
from tools.port_scan import scan_ports
from analyst import analyze
from memory import save_memory
from report import generate_report

def main():
    goal = input("Type the scan target: ")

    print("AI Planner working...")
    decisions = plan(goal)
    print("Ai decisions : ", decisions)

    results = {}

    if decisions.get("scan_web"):
        results["web"] = scan_website()

    if decisions.get("scan_headers"):
        results["headers"] = scan_headers()

    if decisions.get("scan_ports"):
        results["ports"] = scan_ports()

    print("AI Analyst working ...")
    analysis = analyze(results)

    save_memory(goal, decisions, analysis)

    if decisions.get("generate_report"):
        generate_report(results, analysis)

    print(" AI Agent Done :) ")

if __name__ == "__main__":
    main()
