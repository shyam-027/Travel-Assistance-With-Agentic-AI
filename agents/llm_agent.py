import os
import requests
from dotenv import load_dotenv

load_dotenv()

class LLMAgent:
    """Agent responsible for LLM-powered travel recommendations"""
    
    @staticmethod
    def get_travel_advice(origin, destination, duration, budget, cuisine):
        """Get personalized travel advice"""
        
        GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
        
        # Fallback responses if no API key
        if not GROQ_API_KEY:
            return LLMAgent._get_fallback_advice(destination, duration, budget)
        
        prompt = f"""Give 3 short travel tips for {destination}, India. 
        From {origin}. Stay {duration} days. Budget: {budget}. Food: {cuisine}.
        Each tip under 25 words. Be practical and specific."""
        
        try:
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"},
                json={
                    "model": "mixtral-8x7b-32768",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.7,
                    "max_tokens": 200
                },
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                return data["choices"][0]["message"]["content"]
        except:
            pass
        
        return LLMAgent._get_fallback_advice(destination, duration, budget)
    
    @staticmethod
    def _get_fallback_advice(destination, duration, budget):
        """Fallback tips when API is not available"""
        generic_tips = f"""• 📅 Book {destination} hotels 2-3 weeks in advance for best rates
• 🚕 Use local apps like Uber/Ola for convenient transport
• 💰 Keep some cash handy for local markets and street food
• 🥤 Stay hydrated and try local specialties
• 📸 Best time to visit: October to March"""
        return generic_tips
    
    @staticmethod
    def get_personalized_itinerary(destination, nights, budget, travel_mode):
        """Generate day-by-day itinerary"""
        
        GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
        
        if not GROQ_API_KEY:
            return LLMAgent._get_fallback_itinerary(destination, nights)
        
        prompt = f"""Create {nights}-day itinerary for {destination}, India. Budget: {budget}. Transport: {travel_mode}.
        Format: Day X: Activity1 → Activity2 → Activity3"""
        
        try:
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"},
                json={
                    "model": "mixtral-8x7b-32768",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.8,
                    "max_tokens": 300
                },
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                return data["choices"][0]["message"]["content"]
        except:
            pass
        
        return LLMAgent._get_fallback_itinerary(destination, nights)
    
    @staticmethod
    def _get_fallback_itinerary(destination, nights):
        """Fallback itinerary when API is not available"""
        itinerary = f"""Day 1: Arrive in {destination} → Check into hotel → Explore local market → Dinner
Day 2: Morning sightseeing → Lunch at local restaurant → Afternoon exploration → Evening cultural show"""
        if nights >= 3:
            itinerary += f"\nDay 3: Breakfast → Nature walk → Local shopping → Departure"
        return itinerary
    
    @staticmethod
    def get_restaurant_recommendations(destination, cuisine, budget):
        """Get restaurant recommendations"""
        
        GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
        
        if not GROQ_API_KEY:
            return LLMAgent._get_fallback_restaurants(cuisine)
        
        prompt = f"""Recommend 3 restaurants in {destination}, India.
        Cuisine: {cuisine}. Budget: {budget}.
        Format: • Restaurant Name (Cuisine, Price range)"""
        
        try:
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"},
                json={
                    "model": "mixtral-8x7b-32768",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.7,
                    "max_tokens": 200
                },
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                content = data["choices"][0]["message"]["content"]
                # Parse the response
                restaurants = []
                for line in content.split('\n'):
                    if '•' in line:
                        restaurants.append({"name": line.replace('•', '').strip(), "cuisine": cuisine, "price": "₹₹"})
                return restaurants if restaurants else LLMAgent._get_fallback_restaurants(cuisine)
        except:
            pass
        
        return LLMAgent._get_fallback_restaurants(cuisine)
    
    @staticmethod
    def _get_fallback_restaurants(cuisine):
        """Fallback restaurants"""
        return [
            {"name": f"Popular {cuisine} Restaurant", "cuisine": cuisine, "price": "₹₹"},
            {"name": "Local Food Court", "cuisine": "Multi-cuisine", "price": "₹₹"},
            {"name": "Street Food Corner", "cuisine": "Street Food", "price": "₹"}
        ]