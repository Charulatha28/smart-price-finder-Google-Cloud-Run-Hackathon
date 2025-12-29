from fastapi import APIRouter, Query
from app.services.normalizer import normalize_item
from app.services.places import find_stores_nearby
from app.services.comparator import rank_stores

import google.generativeai as genai
from app.config import GEMINI_API_KEY

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)
advisor_model = genai.GenerativeModel("gemini-2.5-flash")

router = APIRouter()


def ai_advisor(best, estimates):
    prompt = f"""
You are a helpful grocery shopping advisor.

Best store: {best}
Price comparison list: {estimates}

Write a friendly summary of 2-3 sentences.
Do NOT repeat prices. Make it supportive and helpful.
"""
    try:
        response = advisor_model.generate_content(prompt)
        return response.text.strip()
    except:
        return "Prices may vary — consider checking store promotions before purchasing."


@router.post("/recommend")
def recommend(item_query: str = Query(...), user_location: str = Query(...)):

    item = normalize_item(item_query)

    store_objects = find_stores_nearby(user_location, item["item"])

    ranked = rank_stores(item, store_objects)

    ai_summary = ai_advisor(ranked.get("best"), ranked.get("estimates", []))

    return {
        "item": item,
        "stores": store_objects,
        "best": ranked.get("best"),
        "ranked": ranked.get("ranked", []),
        "estimates": ranked.get("estimates", []),
        "explanation": ranked.get("explanation", ""),
        "ai_summary": ai_summary,
        "caveats": ranked.get("caveats", []),
        "substitutes": ranked.get("substitutes", [])  
    }
