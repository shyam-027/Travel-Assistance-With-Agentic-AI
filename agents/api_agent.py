import os
import requests
from dotenv import load_dotenv

load_dotenv()

class APIAgent:
    """Agent responsible for all external API calls"""
    
    @staticmethod
    def get_real_distance(origin, destination):
        """Get real road distance from OpenRouteService API"""
        KEY = os.getenv("MAPS_API_KEY", "")
        if not KEY:
            return None
        
        geo_url = "https://api.openrouteservice.org/geocode/search"
        try:
            # Geocode origin
            or_resp = requests.get(geo_url, params={"api_key": KEY, "text": f"{origin}, India"}, timeout=8).json()
            if not or_resp.get("features"):
                return None
            
            # Geocode destination
            dest_resp = requests.get(geo_url, params={"api_key": KEY, "text": f"{destination}, India"}, timeout=8).json()
            if not dest_resp.get("features"):
                return None
            
            oc = or_resp["features"][0]["geometry"]["coordinates"]
            dc = dest_resp["features"][0]["geometry"]["coordinates"]
            
            # Get route
            route_resp = requests.post(
                "https://api.openrouteservice.org/v2/directions/driving-car/json",
                headers={"Authorization": KEY},
                json={"coordinates": [oc, dc]},
                timeout=15
            ).json()
            
            if "routes" in route_resp and route_resp["routes"]:
                s = route_resp["routes"][0]["summary"]
                return {
                    "distance_km": round(s["distance"] / 1000, 1),
                    "duration_mins": round(s["duration"] / 60, 0),
                    "duration_hours": round(s["duration"] / 3600, 1)
                }
            return None
        except Exception:
            return None
    
    @staticmethod
    def get_real_flights(origin, destination, date):
        """Get real flight prices from SerpAPI"""
        KEY = os.getenv("SERPAPI_KEY", "")
        if not KEY:
            return None
        
        try:
            resp = requests.get("https://serpapi.com/search", timeout=10, params={
                "engine": "google_flights",
                "q": f"flights from {origin} to {destination}",
                "outbound_date": date,
                "currency": "INR",
                "hl": "en",
                "api_key": KEY
            })
            data = resp.json()
            
            flights = []
            for f in data.get("best_flights", data.get("other_flights", []))[:3]:
                legs = f.get("flights", [{}])
                flights.append({
                    "airline": legs[0].get("airline", "N/A"),
                    "price": f"₹{f.get('price', 0):,}",
                    "duration": f"{f.get('total_duration', 0)//60}h {f.get('total_duration', 0)%60}m",
                    "stops": "Direct" if len(legs) == 1 else f"{len(legs)-1} stop(s)"
                })
            return flights if flights else None
        except Exception:
            return None
    
    @staticmethod
    def get_real_places(location, place_type="attractions"):
        """Get real places from Foursquare API"""
        KEY = os.getenv("FOURSQUARE_API_KEY", "")
        if not KEY:
            return None
        
        try:
            query = "tourist attractions" if place_type == "attractions" else "restaurants"
            resp = requests.get(
                "https://api.foursquare.com/v3/places/search",
                headers={"Accept": "application/json", "Authorization": KEY},
                params={"near": location, "query": query, "limit": 6},
                timeout=10
            )
            data = resp.json()
            
            places = []
            for p in data.get("results", []):
                places.append({
                    "name": p.get("name", "N/A"),
                    "address": p.get("location", {}).get("formatted_address", "")[:50],
                    "rating": p.get("rating", ""),
                    "price": "₹" * p.get("price", 2) if p.get("price") else ""
                })
            return places if places else None
        except Exception:
            return None