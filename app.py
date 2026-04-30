import streamlit as st
import re
import os
import math
from datetime import datetime
from dotenv import load_dotenv
from agents import DataAgent, DistanceAgent, CostAgent, DestinationAgent, PlacesAgent, LLMAgent

load_dotenv()

st.set_page_config(
    page_title="VoyageAI | Smart Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================================
# WARM PROFESSIONAL UI STYLING
# ============================================================================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #fef3c7 0%, #fde68a 50%, #fcd34d 100%);
    }
    
    #MainMenu, footer, header, .stDeployButton {
        display: none;
    }
    
    .glass-card {
        background: rgba(255, 251, 235, 0.85);
        backdrop-filter: blur(10px);
        border: 1px solid #fbbf24;
        border-radius: 24px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        color: #78350f;
    }
    
    .glass-card h3 {
        color: #ea580c;
        margin-bottom: 1rem;
    }
    
    .suggestion-card {
        background: rgba(245, 158, 11, 0.12);
        border: 1px solid #fbbf24;
        border-radius: 16px;
        padding: 1rem;
        transition: all 0.2s;
        cursor: pointer;
        margin: 0.3rem;
        color: #78350f;
    }
    
    .suggestion-card strong {
        color: #ea580c;
    }
    
    .suggestion-card:hover {
        background: rgba(245, 158, 11, 0.25);
        transform: translateY(-2px);
    }
    
    .hero {
        text-align: center;
        padding: 1.5rem;
        background: linear-gradient(135deg, #fffbeb, #fef3c7);
        border-radius: 32px;
        margin-bottom: 1.2rem;
        border: 2px solid #fbbf24;
    }
    
    .hero h1 {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #ea580c, #f59e0b);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    
    .hero p {
        color: #78350f;
        margin-top: 0.3rem;
    }
    
    .metric-card {
        background: rgba(255, 255, 255, 0.9);
        border: 1px solid #fde68a;
        border-radius: 16px;
        padding: 0.8rem;
        text-align: center;
        color: #78350f;
    }
    
    .metric-label {
        font-size: 0.65rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #b45309;
        font-weight: 600;
    }
    
    .metric-value {
        font-size: 1.6rem;
        font-weight: 700;
        color: #ea580c;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #f59e0b, #ea580c);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.5rem 1.2rem;
        font-weight: 600;
        transition: all 0.2s;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        background: linear-gradient(135deg, #ea580c, #c2410c);
    }
    
    /* FIXED - Dark text on light background */
    .place-card {
        background: linear-gradient(135deg, #fff7ed, #fffbeb);
        border: 1px solid #fde68a;
        border-radius: 12px;
        padding: 0.7rem 1rem;
        margin-bottom: 0.5rem;
        transition: all 0.2s;
        color: #78350f;
    }
    
    .place-card strong {
        color: #ea580c;
        font-weight: 600;
    }
    
    .place-card:hover {
        background: linear-gradient(135deg, #fffbeb, #fff7ed);
        transform: translateX(3px);
    }
    
    .restaurant-card {
        background: linear-gradient(135deg, #fff7ed, #fffbeb);
        border: 1px solid #fde68a;
        border-radius: 12px;
        padding: 0.7rem 1rem;
        margin-bottom: 0.5rem;
        color: #78350f;
    }
    
    .restaurant-card strong {
        color: #ea580c;
    }
    
    .total-banner {
        background: linear-gradient(135deg, #ea580c, #f59e0b);
        border-radius: 20px;
        padding: 1.2rem;
        text-align: center;
        margin: 1rem 0;
        color: white;
    }
    
    .stTextInput > div > div > input, .stNumberInput > div > div > input {
        background: #fffbeb;
        border: 2px solid #fbbf24;
        border-radius: 12px;
        color: #78350f;
        padding: 0.6rem 1rem;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #ea580c;
        box-shadow: 0 0 0 2px rgba(234,88,12,0.2);
    }
    
    .stSelectbox > div > div {
        background: #fffbeb;
        border: 2px solid #fbbf24;
        border-radius: 12px;
        color: #78350f;
    }
    
    hr {
        margin: 0.8rem 0;
        border-color: #fde68a;
    }
    
    .streamlit-expanderHeader {
        background: #fffbeb;
        border: 1px solid #fde68a;
        border-radius: 12px;
        color: #78350f;
    }
    
    ::-webkit-scrollbar {
        width: 6px;
    }
    ::-webkit-scrollbar-track {
        background: #fef3c7;
    }
    ::-webkit-scrollbar-thumb {
        background: #f59e0b;
        border-radius: 3px;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SESSION STATE
# ============================================================================

if 'step' not in st.session_state:
    st.session_state.step = 1
if 'trip_data' not in st.session_state:
    st.session_state.trip_data = {}
if 'plan_generated' not in st.session_state:
    st.session_state.plan_generated = False
if 'show_suggestions' not in st.session_state:
    st.session_state.show_suggestions = False
if 'suggestions' not in st.session_state:
    st.session_state.suggestions = []
if 'context_memory' not in st.session_state:
    st.session_state.context_memory = {}

def next_step():
    st.session_state.step += 1
    st.rerun()

def prev_step():
    st.session_state.step -= 1
    st.rerun()

def reset_trip():
    for key in list(st.session_state.keys()):
        if key not in ['step', 'plan_generated']:
            del st.session_state[key]
    st.session_state.step = 1
    st.session_state.plan_generated = False
    st.rerun()

# Hero Section
st.markdown("""
<div class="hero">
    <h1>✈️ VoyageAI</h1>
    <p>Intelligent travel planning with real Indian destinations | Warm & Smart</p>
</div>
""", unsafe_allow_html=True)

# ============================================================================
# STEP 1: ORIGIN
# ============================================================================

if st.session_state.step == 1 and not st.session_state.plan_generated:
    with st.container():
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 📍 Where are you starting from?")
        
        st.markdown("**Popular starting points:**")
        major_cities = ["Chennai", "Mumbai", "Delhi", "Bangalore", "Kolkata", "Hyderabad", "Pune", "Ahmedabad"]
        cols = st.columns(4)
        for i, city in enumerate(major_cities):
            with cols[i % 4]:
                if st.button(city, key=f"origin_{city}", use_container_width=True):
                    st.session_state.trip_data['origin'] = city
                    st.session_state.context_memory['origin'] = city
                    next_step()
        
        st.markdown("---")
        origin = st.text_input("Or type your city", placeholder="e.g., Coimbatore, Nagpur, Lucknow")
        
        col1, col2 = st.columns([1, 4])
        with col1:
            if st.button("Continue →", use_container_width=True):
                if origin and origin.strip():
                    st.session_state.trip_data['origin'] = origin.strip()
                    st.session_state.context_memory['origin'] = origin.strip()
                    next_step()
                else:
                    st.error("Please enter your starting city")
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# STEP 2: DESTINATION
# ============================================================================

elif st.session_state.step == 2 and not st.session_state.plan_generated:
    with st.container():
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 🌍 Where do you want to go?")
        
        st.markdown("**What kind of vacation are you looking for?**")
        pref_cols = st.columns(4)
        preferences = [
            ("🏔️ Mountains", "mountains"), ("🏖️ Beaches", "beach"),
            ("🏰 Heritage", "heritage"), ("🕉️ Spiritual", "spiritual"),
            ("🚣 Backwaters", "backwaters"), ("🧗 Adventure", "adventure")
        ]
        
        for idx, (label, key) in enumerate(preferences):
            with pref_cols[idx % 4]:
                if st.button(label, key=f"pref_{key}", use_container_width=True):
                    suggestions = DestinationAgent.suggest_by_preference(key)
                    st.session_state.suggestions = suggestions
                    st.session_state.show_suggestions = True
        
        if st.session_state.show_suggestions and st.session_state.suggestions:
            st.markdown("---")
            st.markdown("**✨ Recommended destinations:**")
            sugg_cols = st.columns(3)
            for idx, dest in enumerate(st.session_state.suggestions[:6]):
                with sugg_cols[idx % 3]:
                    st.markdown(f"""
                    <div class="suggestion-card">
                        <strong>📍 {dest['name']}</strong>
                        <div style="font-size: 0.7rem; color: #b45309;">{dest['state']}</div>
                        <div style="font-size: 0.75rem; margin-top: 0.5rem;">✨ {dest['spots'][0]}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    if st.button(f"Select {dest['name']}", key=f"sugg_{dest['name']}", use_container_width=True):
                        st.session_state.trip_data['destination'] = dest['name']
                        st.session_state.context_memory['destination'] = dest['name']
                        next_step()
        
        st.markdown("---")
        st.markdown("**🔥 Popular destinations:**")
        popular_dests = ["Goa", "Manali", "Jaipur", "Ooty", "Mumbai", "Kerala", "Pondicherry", "Shimla"]
        dest_cols = st.columns(4)
        for i, dest in enumerate(popular_dests):
            with dest_cols[i % 4]:
                if st.button(dest, key=f"pop_{dest}", use_container_width=True):
                    st.session_state.trip_data['destination'] = dest
                    st.session_state.context_memory['destination'] = dest
                    next_step()
        
        st.markdown("---")
        other_dest = st.text_input("Or type your destination", placeholder="e.g., Hampi, Varanasi, Khajuraho")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("← Back", use_container_width=True):
                prev_step()
        with col2:
            if st.button("Continue →", use_container_width=True):
                if other_dest and other_dest.strip():
                    st.session_state.trip_data['destination'] = other_dest.strip()
                    st.session_state.context_memory['destination'] = other_dest.strip()
                    next_step()
                else:
                    st.warning("Please select or enter a destination")
        st.markdown('</div>', unsafe_allow_html=True)

# STEP 3: TRAVEL MODE (FIXED - Using DistanceAgent properly)
elif st.session_state.step == 3 and not st.session_state.plan_generated:
    with st.container():
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 🚗 How are you traveling?")
        
        origin = st.session_state.trip_data.get('origin', '')
        dest = st.session_state.trip_data.get('destination', '')
        
        if origin and dest:
            with st.spinner("Distance Agent calculating accurate distance..."):
                # USE THE DISTANCE AGENT - NOT a separate function
                dist_data = DistanceAgent.calculate_distance(origin, dest)
                st.session_state.trip_data['distance'] = dist_data['road_distance']
                st.session_state.trip_data['duration_mins'] = dist_data['duration_mins']
                
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">📏 Road Distance</div>
                        <div class="metric-value">{dist_data['road_distance']} km</div>
                        <div style="font-size:0.7rem;">{dist_data.get('source', 'Calculated')}</div>
                    </div>
                    """, unsafe_allow_html=True)
                with col2:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">⏱️ Travel Time</div>
                        <div class="metric-value">{dist_data['duration_formatted']}</div>
                        <div style="font-size:0.7rem;">Estimated travel duration</div>
                    </div>
                    """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("**Select your mode:**")
        
        mode_cols = st.columns(4)
        modes = [("✈️ Flight", "flight"), ("🚂 Train", "train"), ("🚗 Car", "car"), ("🏍️ Bike", "bike")]
        
        for idx, (label, mode_key) in enumerate(modes):
            with mode_cols[idx]:
                if st.button(label, key=f"mode_{mode_key}", use_container_width=True):
                    st.session_state.trip_data['travel_mode'] = mode_key
                    st.session_state.context_memory['travel_mode'] = mode_key
                    next_step()
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("← Back", use_container_width=True):
                prev_step()
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# STEP 4: STAY DURATION
# ============================================================================

elif st.session_state.step == 4 and not st.session_state.plan_generated:
    with st.container():
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 🏨 How long will you stay?")
        
        nights = st.number_input("Number of nights", min_value=1, max_value=30, value=2, step=1)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("← Back", use_container_width=True):
                prev_step()
        with col2:
            if st.button("Continue →", use_container_width=True):
                st.session_state.trip_data['nights'] = nights
                st.session_state.context_memory['nights'] = nights
                next_step()
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# STEP 5: BUDGET
# ============================================================================

elif st.session_state.step == 5 and not st.session_state.plan_generated:
    with st.container():
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 💰 Your budget preference")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div style="text-align:center; padding:0.5rem;">
                <div style="font-size:2rem;">🎒</div>
                <div style="font-weight:600;">Budget</div>
                <div style="font-size:0.75rem;">₹800-2,000/night</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Select Budget", key="budget_budget", use_container_width=True):
                st.session_state.trip_data['budget_tier'] = "Budget"
                st.session_state.context_memory['budget_tier'] = "Budget"
                next_step()
        
        with col2:
            st.markdown("""
            <div style="text-align:center; padding:0.5rem;">
                <div style="font-size:2rem;">🏨</div>
                <div style="font-weight:600;">Mid-Range</div>
                <div style="font-size:0.75rem;">₹2,200-5,000/night</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Select Mid-Range", key="budget_mid", use_container_width=True):
                st.session_state.trip_data['budget_tier'] = "Mid"
                st.session_state.context_memory['budget_tier'] = "Mid"
                next_step()
        
        with col3:
            st.markdown("""
            <div style="text-align:center; padding:0.5rem;">
                <div style="font-size:2rem;">✨</div>
                <div style="font-weight:600;">Premium</div>
                <div style="font-size:0.75rem;">₹5,000+/night</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Select Premium", key="budget_premium", use_container_width=True):
                st.session_state.trip_data['budget_tier'] = "Premium"
                st.session_state.context_memory['budget_tier'] = "Premium"
                next_step()
        
        if st.button("← Back", use_container_width=True):
            prev_step()
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# STEP 6: FOOD PREFERENCE
# ============================================================================

elif st.session_state.step == 6 and not st.session_state.plan_generated:
    with st.container():
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 🍽️ Food Preferences")
        
        cuisine_options = ["Local Specialties", "North Indian", "South Indian", "Asian", "Continental", "Seafood", "Street Food"]
        selected = st.selectbox("I prefer", cuisine_options, index=0)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("← Back", use_container_width=True):
                prev_step()
        with col2:
            if st.button("Continue →", use_container_width=True):
                st.session_state.trip_data['cuisine'] = selected
                st.session_state.context_memory['cuisine'] = selected
                next_step()
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# STEP 7: RENTAL (Skip for bike/car)
# ============================================================================

elif st.session_state.step == 7 and not st.session_state.plan_generated:
    travel_mode = st.session_state.trip_data.get('travel_mode', '')
    
    # Skip rental for bike/car
    if travel_mode in ['car', 'bike']:
        st.session_state.trip_data['rental'] = {'needed': False}
        next_step()
    else:
        with st.container():
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown("### 🚙 Need local transport?")
            
            rental_needed = st.radio("Will you need a rental?", ["No", "Yes"], index=0, horizontal=True)
            
            if rental_needed == "Yes":
                vehicle_type = st.selectbox("Vehicle type", ["Scooter", "Bike", "Hatchback", "Sedan", "SUV"])
                rental_days = st.number_input("Days needed", min_value=1, max_value=30, value=min(3, st.session_state.trip_data.get('nights', 3)))
                st.session_state.trip_data['rental'] = {'needed': True, 'type': vehicle_type, 'days': rental_days}
            else:
                st.session_state.trip_data['rental'] = {'needed': False}
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("← Back", use_container_width=True):
                    prev_step()
            with col2:
                if st.button("Continue →", use_container_width=True):
                    next_step()
            st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# STEP 8: GENERATE PLAN
# ============================================================================

elif st.session_state.step == 8 and not st.session_state.plan_generated:
    with st.container():
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### ✅ Review & Generate")
        
        trip = st.session_state.trip_data
        dest_info = DataAgent.get_city_data(trip.get('destination', ''))
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            **📍 From:** {trip.get('origin', 'N/A')}  
            **🌍 To:** {trip.get('destination', 'N/A')} ({dest_info.get('state', 'India')})  
            **🚗 Mode:** {trip.get('travel_mode', 'car').title()}  
            **🏨 Nights:** {trip.get('nights', 2)}  
            """)
        with col2:
            st.markdown(f"""
            **💰 Budget:** {trip.get('budget_tier', 'Mid')}  
            **🍽️ Cuisine:** {trip.get('cuisine', 'Local')}  
            **🚙 Rental:** {'Yes' if trip.get('rental', {}).get('needed') else 'No'}  
            **📏 Distance:** {trip.get('distance', 'Calculating')} km  
            """)
        
        # Show travel note for bike/car
        if trip.get('travel_mode') in ['car', 'bike']:
            days = max(1, round(trip.get('distance', 500) / 60 / 8))
            st.info(f"⚠️ **Travel Note:** By {trip.get('travel_mode')}, this journey will take approximately **{days} day(s)** of travel time (8-10 hours driving per day).")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("← Back to edit", use_container_width=True):
                prev_step()
        with col2:
            if st.button("✨ Generate My Plan", use_container_width=True):
                with st.spinner("🎨 Creating your personalized travel plan..."):
                    dest = trip.get('destination', '')
                    
                    travel_cost = CostAgent.travel_cost(trip.get('distance', 500), trip.get('travel_mode', 'car'))
                    hotel_cost = CostAgent.hotel_cost(dest, trip.get('nights', 2), trip.get('budget_tier', 'Mid'))
                    food_cost = CostAgent.food_cost(trip.get('nights', 2), trip.get('budget_tier', 'Mid'))
                    
                    rental_cost = None
                    if trip.get('rental', {}).get('needed'):
                        rental_cost = CostAgent.rental_cost(trip['rental']['type'], trip['rental']['days'])
                    
                    spots = PlacesAgent.get_tourist_spots(dest)
                    restaurants = PlacesAgent.get_restaurants(trip.get('cuisine', 'Local'))
                    
                    # LLM content
                    groq_key = os.getenv("GROQ_API_KEY", "")
                    llm_tips = None
                    llm_itinerary = None
                    
                    if groq_key:
                        llm_tips = LLMAgent.get_travel_advice(
                            trip.get('origin', ''), dest,
                            trip.get('nights', 2), trip.get('budget_tier', 'Mid'),
                            trip.get('cuisine', 'Local')
                        )
                        llm_itinerary = LLMAgent.get_personalized_itinerary(
                            dest, trip.get('nights', 2),
                            trip.get('budget_tier', 'Mid'), trip.get('travel_mode', 'car')
                        )
                    
                    total = travel_cost['cost'] + hotel_cost['total'] + food_cost['total']
                    if rental_cost:
                        total += rental_cost['total']
                    
                    st.session_state.plan = {
                        'trip': trip, 'distance': trip.get('distance', 500),
                        'travel': travel_cost, 'hotel': hotel_cost, 'food': food_cost,
                        'rental': rental_cost, 'spots': spots, 'restaurants': restaurants,
                        'total': total, 'city_info': dest_info,
                        'llm_tips': llm_tips, 'llm_itinerary': llm_itinerary
                    }
                    st.session_state.plan_generated = True
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# FINAL PLAN DISPLAY
# ============================================================================

if st.session_state.plan_generated:
    plan = st.session_state.plan
    trip = plan['trip']
    travel_mode = trip.get('travel_mode', 'car')
    
    st.balloons()
    
    st.markdown(f"""
    <div class="glass-card">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
            <div>
                <div style="font-size: 0.7rem; color: #b45309; text-transform: uppercase;">✨ Your Custom Trip</div>
                <div style="font-size: 2rem; font-weight: 700; margin: 0.25rem 0; color: #78350f;">
                    {trip.get('origin')} → {trip.get('destination')}
                </div>
                <div style="color: #b45309;">{plan.get('city_info', {}).get('state', 'India')}</div>
            </div>
            <div>
                <div style="font-size: 0.7rem; color: #b45309;">{plan['distance']} km road distance</div>
                <div style="font-size: 1.2rem;">{plan['travel']['icon']} {travel_mode.title()}</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Travel note for bike/car
    if travel_mode in ['car', 'bike']:
        days = max(1, round(plan['distance'] / 60 / 8))
        st.info(f"🚗 **Journey Note:** By {travel_mode}, this will take approximately **{days} day(s)** of travel time (8-10 hours driving per day). Plan for rest stops!")
    
    # AI Itinerary
    if plan.get('llm_itinerary'):
        st.markdown("### 📅 AI-Powered Itinerary")
        st.markdown(f"""
        <div style="background: rgba(245,158,11,0.08); border-left: 3px solid #f59e0b; padding: 1rem; border-radius: 12px; margin: 0.5rem 0;">
            {plan['llm_itinerary']}
        </div>
        """, unsafe_allow_html=True)
    
    # Cost Breakdown
    st.markdown("### 💰 Cost Breakdown")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">✈️ Travel</div>
            <div class="metric-value">₹{plan['travel']['cost']:,}</div>
            <div style="font-size: 0.7rem; opacity: 0.7;">{plan['travel']['breakdown']}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">🏨 Accommodation</div>
            <div class="metric-value">₹{plan['hotel']['total']:,}</div>
            <div style="font-size: 0.7rem; opacity: 0.7;">{plan['hotel']['per_night_range']} / night</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">🍽️ Food</div>
            <div class="metric-value">₹{plan['food']['total']:,}</div>
            <div style="font-size: 0.7rem; opacity: 0.7;">{plan['food']['daily_range']} / day</div>
        </div>
        """, unsafe_allow_html=True)
    
    if plan['rental']:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">🚙 Local Transport</div>
            <div class="metric-value">₹{plan['rental']['total']:,}</div>
            <div style="font-size: 0.7rem; opacity: 0.7;">{plan['rental']['per_day_range']} / day</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Total Banner
    st.markdown(f"""
    <div class="total-banner">
        <div style="font-size: 0.8rem; letter-spacing: 2px; text-transform: uppercase; opacity: 0.9;">Estimated Total</div>
        <div style="font-size: 3rem; font-weight: 700;">₹{plan['total']:,}</div>
        <div style="font-size: 0.8rem; opacity: 0.9;">Includes travel, stay, and meals</div>
    </div>
    """, unsafe_allow_html=True)
    
    # AI Travel Tips
    if plan.get('llm_tips'):
        st.markdown("### 💡 AI Travel Tips")
        st.markdown(f"""
        <div style="background: rgba(245,158,11,0.08); border-radius: 12px; padding: 1rem; margin: 0.5rem 0;">
            {plan['llm_tips']}
        </div>
        """, unsafe_allow_html=True)
    
    # Tourist Spots - FIXED with better text visibility
    st.markdown("### 🏛️ Must-Visit Attractions")
    st.markdown('<div style="color: #78350f; margin-bottom: 0.5rem;">✨ Popular places to explore</div>', unsafe_allow_html=True)
    spots_cols = st.columns(2)
    for idx, spot in enumerate(plan['spots'][:6]):
        with spots_cols[idx % 2]:
            st.markdown(f"""
            <div class="place-card">
                <strong>{spot['type']}</strong> {spot['name']}
            </div>
            """, unsafe_allow_html=True)
    
    # Restaurants - FIXED with better text visibility
    st.markdown("### 🍴 Where to Eat")
    st.markdown('<div style="color: #78350f; margin-bottom: 0.5rem;">🍽️ Recommended by locals</div>', unsafe_allow_html=True)
    resto_cols = st.columns(2)
    for idx, resto in enumerate(plan['restaurants'][:4]):
        with resto_cols[idx % 2]:
            st.markdown(f"""
            <div class="restaurant-card">
                <strong>{resto['name']}</strong><br>
                <span style="font-size: 0.75rem; color: #b45309;">{resto.get('cuisine', 'Multi-cuisine')} · {resto.get('price', '₹₹')}</span>
            </div>
            """, unsafe_allow_html=True)
    
    # Travel Tips
    with st.expander("💡 Travel Tips", expanded=False):
        st.markdown("""
        - **Book in advance:** Hotels and flights cheapest 30-45 days before
        - **Local transport:** Uber/Ola in cities, local autos for short distances
        - **Best season:** Oct-March ideal for most Indian destinations
        - **Packing:** Light cotton for plains, warm clothes for hill stations
        - **Safety:** Share itinerary, keep ID copies, stay hydrated
        """)
    
    # Download and Reset
    col1, col2 = st.columns(2)
    with col1:
        plan_text = f"""VOYAGEAI TRAVEL PLAN
{'='*50}
From: {trip.get('origin')}
To: {trip.get('destination')}
Distance: {plan['distance']} km
Mode: {travel_mode.title()}
Nights: {trip.get('nights')}
Budget: {trip.get('budget_tier')}

COSTS:
• Travel: ₹{plan['travel']['cost']:,}
• Hotel: ₹{plan['hotel']['total']:,}
• Food: ₹{plan['food']['total']:,}
{f'• Rental: ₹{plan["rental"]["total"]:,}' if plan['rental'] else ''}
TOTAL: ₹{plan['total']:,}

ATTRACTIONS:
{chr(10).join(['• ' + s['name'] for s in plan['spots'][:6]])}

RESTAURANTS:
{chr(10).join(['• ' + r['name'] for r in plan['restaurants'][:4]])}

{plan.get('llm_tips', '')}
"""
        st.download_button("📄 Download Plan", data=plan_text, 
            file_name=f"voyageai_{trip.get('destination', 'trip').lower().replace(' ', '_')}.txt", 
            use_container_width=True)
    
    with col2:
        if st.button("🔄 Plan New Trip", use_container_width=True):
            reset_trip()