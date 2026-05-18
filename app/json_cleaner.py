import json

def clean_ai_json(response_text):

    response_text = response_text.strip()

    if response_text.startswith("```json"):
        response_text = response_text.replace("```json", "")
        response_text = response_text.replace("```", "")

    return json.loads(response_text)
