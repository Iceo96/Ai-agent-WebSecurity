import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY")
MODEL_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"

if not HF_API_KEY:
    print("Warning: HF_API_KEY not found in .env")

headers = {
    "Authorization": f"Bearer {HF_API_KEY}",
    "Content-Type": "application/json"
}

def plan(goal: str) -> dict:
    prompt = f"""
You are an AI Security Planner.
Based on the goal below, decide what should be scanned.

Goal:
{goal}

Return ONLY JSON in this format:
{{
  "scan_web": true,
  "scan_headers": true,
  "scan_ports": false,
  "generate_report": true
}}
"""

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 200,
            "temperature": 0
        }
    }

    response = requests.post(
        MODEL_URL,
        headers=headers,
        json=payload,
        timeout=60
    )

    data = response.json()

    # Model loading or api error
    if isinstance(data, dict) and "error" in data:
        print("Model loading or API error, using fallback decisions")
        return fallback_decisions()

    #Extract text
    if isinstance(data, list):
        text = data[0].get("generated_text", "")
    else:
        text = data.get("generated_text", "")

    try:
        json_part = text[text.find("{"): text.rfind("}") + 1]
        decisions = json.loads(json_part)

        # check the access keys
        required_keys = {"scan_web", "scan_headers", "scan_ports", "generate_report"}
        if not required_keys.issubset(decisions.keys()):
            raise ValueError("Invalid decision keys")

        return decisions

    except Exception:
        return fallback_decisions()

def fallback_decisions():
    return {
        "scan_web": True,
        "scan_headers": True,
        "scan_ports": True,
        "generate_report": True
    }
