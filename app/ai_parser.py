from openai import OpenAI

client = OpenAI(
    api_key="YOUR_OPENAI_API_KEY"
)

def parse_statement_ai(text):

    prompt = f"""
You are a bank statement parser.

Extract ALL transactions from this bank statement.

Return ONLY valid JSON.

Format:

[
  {{
    "date": "2026-01-01",
    "description": "Amazon",
    "amount": -19.99
  }}
]

Bank Statement:
{text}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content
