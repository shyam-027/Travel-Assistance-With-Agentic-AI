from .data_agent import DataAgent

class DestinationAgent:
    """Agent responsible for destination suggestions and recommendations"""
    
    @staticmethod
    def suggest_by_preference(preference):
        """Suggest destinations based on vacation type"""
        suggestions_map = {
            "mountains": ["Manali", "Shimla", "Ooty", "Munnar", "Darjeeling", "Nainital"],
            "beach": ["Goa", "Pondicherry", "Gokarna", "Varkala", "Puri", "Diu"],
            "heritage": ["Jaipur", "Udaipur", "Jodhpur", "Madurai", "Mysore", "Hampi"],
            "spiritual": ["Rishikesh", "Haridwar", "Amritsar", "Pushkar", "Varanasi"],
            "backwaters": ["Alleppey", "Kumarakom", "Kollam", "Kochi"],
            "adventure": ["Rishikesh", "Manali", "Shillong", "Coorg", "Wayanad"]
        }
        
        dest_list = suggestions_map.get(preference, suggestions_map["heritage"])
        
        suggestions = []
        for dest in dest_list[:6]:
            city_data = DataAgent.get_city_data(dest)
            suggestions.append({
                "name": dest,
                "state": city_data.get("state", "India"),
                "type": city_data.get("type", "tourist"),
                "spots": city_data.get("spots", ["Popular attractions"])[:2]
            })
        return suggestions
    
    @staticmethod
    def get_vacation_types():
        """Get available vacation types"""
        return [
            ("🏔️ Mountains", "mountains"),
            ("🏖️ Beaches", "beach"),
            ("🏰 Heritage", "heritage"),
            ("🕉️ Spiritual", "spiritual"),
            ("🚣 Backwaters", "backwaters"),
            ("🧗 Adventure", "adventure")
        ]