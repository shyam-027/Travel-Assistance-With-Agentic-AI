from .api_agent import APIAgent

class CostAgent:
    """Agent responsible for all cost calculations"""
    
    @staticmethod
    def travel_cost(distance_km, mode, origin="", destination="", date=""):
        """Calculate travel cost - uses API for flights if available"""
        
        # Try API for real flight prices
        if mode == "flight" and origin and destination and date:
            real_flights = APIAgent.get_real_flights(origin, destination, date)
            if real_flights and len(real_flights) > 0:
                cheapest = min([int(f['price'].replace('₹', '').replace(',', '')) for f in real_flights])
                return {
                    "cost": cheapest,
                    "breakdown": f"Live flight price",
                    "icon": "✈️",
                    "flights": real_flights
                }
        
        # Fallback estimates
        if mode == "car":
            fuel_liters = distance_km / 15
            cost = round(fuel_liters * 102)
            return {"cost": cost, "breakdown": f"{round(fuel_liters, 1)}L petrol @ ₹102/L", "icon": "🚗", "flights": None}
        elif mode == "train":
            if distance_km < 500:
                rate = 1.2
            elif distance_km < 1500:
                rate = 2.0
            else:
                rate = 3.0
            cost = round(distance_km * rate)
            return {"cost": cost, "breakdown": f"Sleeper class | ₹{rate}/km", "icon": "🚂", "flights": None}
        elif mode == "flight":
            if distance_km < 500:
                cost = 3500
            elif distance_km < 1000:
                cost = 5500
            elif distance_km < 2000:
                cost = 8500
            else:
                cost = 12000
            return {"cost": cost, "breakdown": f"Economy class estimate", "icon": "✈️", "flights": None}
        elif mode == "bike":
            fuel_liters = distance_km / 40
            cost = round(fuel_liters * 102)
            return {"cost": cost, "breakdown": f"{round(fuel_liters, 1)}L petrol", "icon": "🏍️", "flights": None}
        else:
            return {"cost": 0, "breakdown": "Unknown", "icon": "❓", "flights": None}
    
    @staticmethod
    def hotel_cost(destination, nights, budget_tier):
        """Estimate hotel costs based on destination type"""
        dest_lower = destination.lower()
        premium_cities = ["mumbai", "delhi", "bangalore", "hyderabad", "chennai", "kolkata"]
        tourist_cities = ["goa", "manali", "jaipur", "udaipur", "ooty", "munnar", "darjeeling"]
        
        if any(city in dest_lower for city in premium_cities):
            rates = {"Budget": (2500, 4000), "Mid": (4500, 7000), "Premium": (8000, 20000)}
        elif any(city in dest_lower for city in tourist_cities):
            rates = {"Budget": (1500, 3000), "Mid": (3500, 6000), "Premium": (7000, 15000)}
        else:
            rates = {"Budget": (1000, 2000), "Mid": (2200, 4000), "Premium": (4500, 10000)}
        
        min_rate, max_rate = rates.get(budget_tier, rates["Mid"])
        avg_rate = (min_rate + max_rate) // 2
        total = avg_rate * nights
        
        return {
            "per_night_range": f"₹{min_rate:,} - ₹{max_rate:,}",
            "avg_per_night": avg_rate,
            "total": total
        }
    
    @staticmethod
    def food_cost(nights, budget_tier):
        """Calculate food cost based on budget"""
        daily_food = {"Budget": (300, 500), "Mid": (600, 1000), "Premium": (1200, 2500)}
        min_food, max_food = daily_food.get(budget_tier, (500, 800))
        avg_daily = (min_food + max_food) // 2
        total = avg_daily * (nights + 1)
        return {"daily_range": f"₹{min_food} - ₹{max_food}", "avg_daily": avg_daily, "total": total}
    
    @staticmethod
    def rental_cost(vehicle_type, days):
        """Calculate rental cost - ONLY for local rentals, not for travel"""
        rates = {"Scooter": (350, 600), "Bike": (400, 700), "Hatchback": (1200, 1800), "Sedan": (1800, 2800), "SUV": (2800, 4500)}
        min_rate, max_rate = rates.get(vehicle_type, (1500, 2500))
        avg_rate = (min_rate + max_rate) // 2
        return {"per_day_range": f"₹{min_rate} - ₹{max_rate}", "avg_per_day": avg_rate, "total": avg_rate * days}
    
    @staticmethod
    def should_ask_rental(travel_mode):
        """Determine if rental should be asked based on travel mode"""
        # Don't ask for rental if traveling by car or bike (they already have vehicle)
        return travel_mode not in ['car', 'bike']