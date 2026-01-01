import os
import requests
from dotenv import load_dotenv


load_dotenv()

# Hugging Face API
HF_API_KEY = os.getenv("HF_API_KEY")
MODEL_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"

headers = {
    "Authorization": f"Bearer {HF_API_KEY}",
    "Content-Type": "application/json"
}

def analyze(results: dict) -> dict:
    prompt = f"""
You are a cybersecurity expert.

Analyze the following website scan results:

{results}

Assume the reader has basic IT knowledge but no cybersecurity background

For EACH security issue you find, explain clearly using this format:

- Issue name
- What is this issue?
- Why is it dangerous?
- How attackers could abuse it (high-level, no hacking steps)
- Recommended fix

Then give:
- Overall risk level (Low / Medium / High)
- Short executive summary (2–3 lines, simple language)

Write in clear, simple English.
"""

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 600,
            "temperature": 0.3
        }
    }

    response = requests.post(
        MODEL_URL,
        headers=headers,
        json=payload,
        timeout=60
    )

    data = response.json()


    if isinstance(data, dict) and "error" in data:
        return {
            "analysis": "AI model is loading. Please run the scan again in a few seconds."
        }


    if isinstance(data, list):
        text = data[0].get("generated_text", "")
    else:
        text = data.get("generated_text", "")

    return {
        "analysis": text
    }
