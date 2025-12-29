import os
import requests
from dotenv import load_dotenv

load_dotenv()
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")


def search_places(query, location):
    url = (
        "https://maps.googleapis.com/maps/api/place/textsearch/json"
        f"?query={query}"
        f"&location={location}"
        f"&radius=5000"
        f"&key={GOOGLE_MAPS_API_KEY}"
    )
    data = requests.get(url).json()
    return data.get("results", [])


def get_travel_info(origin, destination):
    """Return driving distance & duration"""
    url = (
        "https://maps.googleapis.com/maps/api/directions/json"
        f"?origin={origin}&destination={destination}&mode=driving"
        f"&key={GOOGLE_MAPS_API_KEY}"
    )
    data = requests.get(url).json()

    try:
        leg = data["routes"][0]["legs"][0]
        return {
            "distance_text": leg["distance"]["text"],
            "duration_text": leg["duration"]["text"],
        }
    except:
        return None


def detect_delivery(store_name: str):
    """Simple delivery availability logic without API keys"""
    store = store_name.lower()

    instacart_stores = ["kroger", "target", "aldi", "meijer", "fresh thyme"]
    doordash_stores = ["cvs", "walgreens", "walmart", "7-eleven"]

    if any(x in store for x in instacart_stores):
        return True
    if any(x in store for x in doordash_stores):
        return True
    return False


def find_stores_nearby(item_name: str, user_location: str):
    """
    user_location = "39.1653,-86.5264" OR ZIP converted earlier
    """

    results = search_places(f"{item_name} grocery store", user_location)

    stores = []
    for place in results[:8]:
        lat = place["geometry"]["location"]["lat"]
        lng = place["geometry"]["location"]["lng"]

        travel = get_travel_info(user_location, f"{lat},{lng}")

        stores.append({
            "store": place["name"],
            "address": place.get("formatted_address") or place.get("vicinity"),
            "location": {"lat": lat, "lng": lng},
            "delivery_available": detect_delivery(place["name"]),
            "travel": travel
        })

    return stores
