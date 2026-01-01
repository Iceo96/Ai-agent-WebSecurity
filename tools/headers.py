import requests

def scan_headers(url):
    r = requests.get(url)
    headers = r.headers

    important = [
        "Content-Security-Policy",
        "Strict-Transport-Security",
        "X-Frame-Options",
        "X-Content-Type-Options"
    ]

    return {h: headers.get(h, "Missing") for h in important}
