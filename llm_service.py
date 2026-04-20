import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def decide(problem, options):

    prompt = f"""
You are an expert decision-making assistant.

Problem:
{problem}

Options:
{options}

Provide:
1. Pros & cons of each option
2. Comparison
3. Best option
4. Reason for choosing it

Keep it clear and logical.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    return result["choices"][0]["message"]["content"]