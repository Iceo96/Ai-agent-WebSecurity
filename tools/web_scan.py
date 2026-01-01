import requests

def scan_website(url):
    try:
        r = requests.get(url, timeout=5)
        return {
            "url": url,
            "status_code": r.status_code,
            "https": url.startswith("https")
        }
    except Exception as e:
        return {"error": str(e)}

