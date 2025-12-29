import json
import google.generativeai as genai
from app.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

def normalize_item(text: str):
    """
    Normalize free-text shopping queries into structured format
    Example:
    "2 LB Onion Bag" → {"item": "onion", "size": "2 lb", "quantity": 1}
    """
    
    prompt = f"""
You will convert a grocery shopping phrase to structured data.

User input: "{text}"

Extract:
- item name
- size (if specified: weight, count, or quantity description)
- quantity (if stated; otherwise assume 1)

Return ONLY JSON. Example:
{{"item": "onion", "size": "2 lb", "quantity": 1}}
"""

    response = model.generate_content(prompt)
    output = response.text.strip()

    if output.startswith("```"):
        output = output.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(output)
    except:
        return {"item": text.lower(), "size": "", "quantity": 1}
