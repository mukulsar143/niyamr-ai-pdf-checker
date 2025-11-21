from groq import Groq
from dotenv import load_dotenv
import os
import json
import re

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

async def check_rule_with_llm(document_text: str, rule: str):
    prompt = f"""
You are a compliance checker AI.
Return ONLY a JSON object using exactly this structure:

{{
  "rule": "{rule}",
  "status": "pass" or "fail",
  "evidence": "one short matching sentence or 'not found'",
  "reasoning": "short explanation",
  "confidence": 0-100
}}

Document:
\"\"\"
{document_text}
\"\"\"
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.0,
        max_tokens=300
    )

    raw = response.choices[0].message.content.strip()

    # Try to parse JSON directly
    try:
        return json.loads(raw)
    except:
        pass

    # Extract JSON if wrapped in text using regex
    match = re.search(r"{.*}", raw, re.DOTALL)
    if match:
        try:
            return json.loads(match.group())
        except:
            pass

    # Fallback
    return {
        "rule": rule,
        "status": "fail",
        "evidence": "not found",
        "reasoning": "Model returned invalid JSON",
        "confidence": 5
    }
