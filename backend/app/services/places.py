import requests
from app.config import GOOGLE_MAPS_API_KEY


def geocode_zip_or_coords(location_str: str):
    location_str = location_str.strip()
    if "," in location_str:
        return location_str

    url = (
        "https://maps.googleapis.com/maps/api/geocode/json"
        f"?address={location_str}&key={GOOGLE_MAPS_API_KEY}"
    )
    response = requests.get(url).json()

    if response.get("status") == "OK":
        loc = response["results"][0]["geometry"]["location"]
        return f"{loc['lat']},{loc['lng']}"

    return None


def categorize_item(item_name: str):
    item = item_name.lower()
    if any(x in item for x in ["onion", "tomato", "garlic", "potato", "fruit", "veg"]):
        return "produce"
    if any(x in item for x in ["chicken", "beef", "pork", "fish"]):
        return "meat"
    return "general"


def fetch_places(lat, lng, place_type):
    url = (
        "https://maps.googleapis.com/maps/api/place/nearbysearch/json"
        f"?location={lat},{lng}&radius=6000&type={place_type}&key={GOOGLE_MAPS_API_KEY}"
    )
    return requests.get(url).json().get("results", [])


def get_distance_duration(origin, destination_place_id):
    url = (
        "https://maps.googleapis.com/maps/api/distancematrix/json"
        f"?origins={origin}&destinations=place_id:{destination_place_id}&key={GOOGLE_MAPS_API_KEY}"
    )
    data = requests.get(url).json()

    try:
        row = data["rows"][0]["elements"][0]
        return row["distance"]["text"], row["duration"]["text"]
    except:
        return "unknown", "unknown"


def find_stores_nearby(user_location: str, item_name: str):
    location = geocode_zip_or_coords(user_location)
    if not location:
        return []

    lat, lng = location.split(",")
    category = categorize_item(item_name)

    search_types = ["grocery_or_supermarket", "supermarket", "store"]

    stores = []
    for t in search_types:
        for result in fetch_places(lat, lng, t):

            loc = result.get("geometry", {}).get("location", {})
            distance, duration = get_distance_duration(location, result.get("place_id"))

            stores.append({
                "store": result.get("name"),
                "place_id": result.get("place_id"),
                "distance": distance,
                "duration": duration,
                "latlng": {"lat": loc.get("lat"), "lng": loc.get("lng")}  # ✅ REQUIRED FOR MAP
            })

    unique = {s["store"]: s for s in stores}
    return list(unique.values())[:10]
