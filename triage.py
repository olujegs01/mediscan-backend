import os
import json
from openai import OpenAI

# Safely load API key
api_key = os.getenv("OPENAI_API_KEY")

client = None
if api_key:
    client = OpenAI(api_key=api_key)


def calculate_esi(data):
    # If no API key, use fallback
    if not client:
        print("⚠️ No API key found — using fallback")
        return fallback_esi(data)

    prompt = f"""
    You are an advanced ER triage AI.

    Assess risk for:
    - Heart attack
    - Stroke
    - Sepsis
    - Respiratory failure

    Patient:
    Age: {data.age}
    Symptoms: {data.symptoms}
    Temp: {data.temperature}
    HR: {data.heart_rate}
    RR: {data.respiratory_rate}

    Return JSON:
    {{
      "esi": 1-5,
      "risk_flags": ["..."],
      "reason": "short explanation"
    }}
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        result = json.loads(response.choices[0].message.content)
        return result["esi"]

    except Exception as e:
        print("AI error:", e)
        return fallback_esi(data)


def fallback_esi(data):
    temp = data.temperature
    hr = data.heart_rate
    rr = data.respiratory_rate
    symptoms = data.symptoms.lower()

    if "chest pain" in symptoms or hr > 130 or rr > 30:
        return 1

    if temp > 39 or "shortness of breath" in symptoms:
        return 2

    if temp > 38 or hr > 100:
        return 3

    if "pain" in symptoms:
        return 4

    return 5
