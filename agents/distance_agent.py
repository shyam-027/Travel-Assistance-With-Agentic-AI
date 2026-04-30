import math
from .data_agent import DataAgent
from .api_agent import APIAgent

class DistanceAgent:
    """Agent responsible for distance calculations between cities"""
    
    @staticmethod
    def haversine_distance(lat1, lon1, lat2, lon2):
        """Calculate straight-line distance using haversine formula"""
        R = 6371
        lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
        c = 2 * math.asin(min(1, math.sqrt(a)))
        return round(R * c, 1)
    
    @staticmethod
    def format_duration(duration_mins, travel_mode="car"):
        """Format duration properly - DAYS for car/bike, HOURS for flight/train"""
        if travel_mode in ['car', 'bike']:
            # Show days for road travel
            days = max(1, round(duration_mins / (8 * 60)))
            return f"{days} day(s)"
        else:
            # Show hours for flight/train
            hours = duration_mins / 60
            if hours < 1:
                return f"{int(duration_mins)} min"
            elif hours < 24:
                return f"{int(hours)} hr {int(duration_mins % 60)} min"
            else:
                days = int(hours / 24)
                remaining_hrs = int(hours % 24)
                return f"{days} day(s) {remaining_hrs} hr"
    
    @staticmethod
    def calculate_distance(origin, destination):
        """Calculate distance - tries API first, then database fallback"""
        
        # Try API first for real-time data
        api_distance = APIAgent.get_real_distance(origin, destination)
        if api_distance:
            return {
                "road_distance": api_distance["distance_km"],
                "duration_mins": api_distance["duration_mins"],
                "duration_formatted": DistanceAgent.format_duration(api_distance["duration_mins"], "car"),
                "duration_hours": round(api_distance["duration_mins"] / 60, 1),
                "straight_distance": api_distance.get("straight_distance", api_distance["distance_km"]),
                "source": "Live API Data"
            }
        
        # Fallback to database calculation
        origin_data = DataAgent.get_city_data(origin)
        dest_data = DataAgent.get_city_data(destination)
        
        straight_dist = DistanceAgent.haversine_distance(
            origin_data["lat"], origin_data["lon"],
            dest_data["lat"], dest_data["lon"]
        )
        
        # More accurate road factors for Indian roads
        if straight_dist < 50:
            road_factor = 1.3
        elif straight_dist < 200:
            road_factor = 1.2
        elif straight_dist < 500:
            road_factor = 1.18
        elif straight_dist < 1000:
            road_factor = 1.15
        else:
            road_factor = 1.12
        
        road_distance = round(straight_dist * road_factor, 1)
        
        # Calculate travel time
        if road_distance < 50:
            avg_speed = 35
        elif road_distance < 200:
            avg_speed = 50
        elif road_distance < 500:
            avg_speed = 65
        elif road_distance < 1000:
            avg_speed = 75
        else:
            avg_speed = 80
        
        duration_mins = round((road_distance / avg_speed) * 60)
        
        # Add break time for long journeys
        if duration_mins > 240:
            num_breaks = duration_mins // 240
            duration_mins += num_breaks * 15
        
        return {
            "straight_distance": straight_dist,
            "road_distance": road_distance,
            "duration_mins": duration_mins,
            "duration_formatted": DistanceAgent.format_duration(duration_mins, "car"),
            "duration_hours": round(duration_mins / 60, 1),
            "source": "Database Estimate"
        }
    
    @staticmethod
    def get_travel_days(distance_km, travel_mode):
        """Get travel days for car/bike trips"""
        if travel_mode not in ['car', 'bike']:
            return None
        
        # Assume 8-10 hours driving per day at 60 km/h average
        daily_km = 8 * 60  # 480 km per day
        days = max(1, round(distance_km / daily_km))
        return days