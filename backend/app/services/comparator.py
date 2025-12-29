import google.generativeai as genai
import json
from app.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")


def rank_stores(normalized_item, stores, preference="balanced"):
    grocery_keywords = ["market", "grocery", "super", "mart", "aldi", "food", "whole", "thyme", "trader"]
    filtered = [s for s in stores if any(k in s["store"].lower() for k in grocery_keywords)]
    candidates = filtered if filtered else stores

    prompt = f"""
You are a smart grocery shopping advisor.

The shopper's priority is: **{preference}**

Meaning:
- "cheap" = choose lowest price strongly.
- "fast" = choose closest store by distance/time.
- "quality" = assume fresher/organic/local grocery stores rank higher.
- "balanced" = find best tradeoff among all three.

Item requested:
{json.dumps(normalized_item)}

Nearby store candidates:
{json.dumps(candidates)}

Return STRICT JSON ONLY, no commentary or markdown:

{{
  "estimates": [
    {{
      "store": "Store Name",
      "price_est": <number or null>,
      "pack_note": "Short note about quantity / packaging differences"
    }}
  ],
  "ranked": ["Store1", "Store2", "Store3"],
  "best": "Store Name" or null,
  "explanation": "1–2 friendly sentences explaining choice",
  "caveats": ["bullet point", "bullet point"],
  "substitutes": ["similar item 1", "similar item 2", "similar item 3"]
}}
"""

    response = model.generate_content(prompt)
    text = response.text.strip().replace("```json", "").replace("```", "").strip()

    try:
        data = json.loads(text)
    except:
        return {
            "best": None,
            "ranked": [],
            "estimates": [],
            "explanation": "AI response was unclear.",
            "caveats": ["Try another query or rephrase item."],
            "substitutes": []
        }

    if "substitutes" not in data:
        data["substitutes"] = []

    return data
