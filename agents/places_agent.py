from .data_agent import DataAgent
from .api_agent import APIAgent

class PlacesAgent:
    """Agent responsible for tourist spots and restaurant recommendations"""
    
    @staticmethod
    def get_spot_type(spot_name):
        """Categorize tourist spots with emojis"""
        spot_lower = spot_name.lower()
        if "fort" in spot_lower or "palace" in spot_lower:
            return "🏰 Fort/Palace"
        elif "temple" in spot_lower or "church" in spot_lower or "mosque" in spot_lower:
            return "🛕 Temple/Church"
        elif "beach" in spot_lower:
            return "🏖️ Beach"
        elif "lake" in spot_lower or "falls" in spot_lower:
            return "💧 Lake/Waterfall"
        elif "park" in spot_lower or "garden" in spot_lower:
            return "🌳 Park/Garden"
        else:
            return "📍 Attraction"
    
    @staticmethod
    def get_tourist_spots(destination):
        """Get tourist spots - tries API first, falls back to database"""
        
        # Try API first
        api_spots = APIAgent.get_real_places(destination, "attractions")
        if api_spots:
            return [{"name": spot["name"], "type": PlacesAgent.get_spot_type(spot["name"]), "rating": spot.get("rating", "")} 
                    for spot in api_spots[:6]]
        
        # Fallback to database
        city_data = DataAgent.get_city_data(destination)
        spots = city_data.get("spots", ["Local Market", "Temple", "Park", "Museum", "Garden"])[:6]
        return [{"name": spot, "type": PlacesAgent.get_spot_type(spot)} for spot in spots]
    
    @staticmethod
    def get_restaurants(cuisine):
        """Get restaurant recommendations based on cuisine"""
        restaurants_map = {
            "North Indian": [
                {"name": "Punjab Grill", "cuisine": "North Indian", "price": "₹₹₹"},
                {"name": "Sagar Ratna", "cuisine": "North Indian", "price": "₹₹"},
                {"name": "Haldiram's", "cuisine": "North Indian", "price": "₹₹"}
            ],
            "South Indian": [
                {"name": "Saravana Bhavan", "cuisine": "South Indian", "price": "₹₹"},
                {"name": "Murugan Idli Shop", "cuisine": "South Indian", "price": "₹"},
                {"name": "Annalakshmi", "cuisine": "South Indian", "price": "₹₹₹"}
            ],
            "Street Food": [
                {"name": "Local Chowpatty", "cuisine": "Street Food", "price": "₹"},
                {"name": "Food Truck Hub", "cuisine": "Street Food", "price": "₹"},
                {"name": "Evening Market", "cuisine": "Street Food", "price": "₹"}
            ],
            "Seafood": [
                {"name": "Coastal Bay", "cuisine": "Seafood", "price": "₹₹₹"},
                {"name": "Fish Curry House", "cuisine": "Seafood", "price": "₹₹"},
                {"name": "Marine Delight", "cuisine": "Seafood", "price": "₹₹₹"}
            ]
        }
        
        default = [
            {"name": "Local Dhaba", "cuisine": "Multi-cuisine", "price": "₹₹"},
            {"name": "Food Court", "cuisine": "Multi-cuisine", "price": "₹"},
            {"name": "Premium Restaurant", "cuisine": "International", "price": "₹₹₹"},
            {"name": "Cafe Coffee Day", "cuisine": "Cafe", "price": "₹₹"}
        ]
        
        return restaurants_map.get(cuisine, default)