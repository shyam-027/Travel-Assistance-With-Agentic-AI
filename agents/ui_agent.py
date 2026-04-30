import streamlit as st

class UIAgent:
    """Agent responsible for all UI components and styling"""
    
    @staticmethod
    def apply_styling():
        """Apply warm, fresh custom CSS styling with compact spacing"""
        st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
            
            * {
                font-family: 'Inter', sans-serif;
            }
            
            /* Warm gradient background */
            .stApp {
                background: linear-gradient(135deg, #fef3c7 0%, #fde68a 50%, #fcd34d 100%);
            }
            
            /* Hide default elements */
            #MainMenu, footer, header, .stDeployButton {
                display: none;
            }
            
            /* Remove extra padding and margins */
            .main .block-container {
                padding-top: 1rem !important;
                padding-bottom: 0rem !important;
                max-width: 1200px;
            }
            
            /* Compact chat messages */
            .user-msg {
                background: linear-gradient(135deg, #ea580c, #c2410c);
                color: white;
                padding: 10px 16px;
                border-radius: 20px;
                border-bottom-right-radius: 5px;
                margin: 6px 0;
                max-width: 75%;
                float: right;
                clear: both;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                font-size: 0.95rem;
            }
            
            .ai-msg {
                background: linear-gradient(135deg, #ffffff, #fef3c7);
                color: #78350f;
                padding: 10px 16px;
                border-radius: 20px;
                border-bottom-left-radius: 5px;
                margin: 6px 0;
                max-width: 85%;
                float: left;
                clear: both;
                border: 1px solid #fbbf24;
                box-shadow: 0 2px 8px rgba(0,0,0,0.05);
                font-size: 0.95rem;
            }
            
            .clearfix::after {
                content: "";
                clear: both;
                display: table;
            }
            
            /* Compact chat container */
            .chat-area {
                height: 400px;
                overflow-y: auto;
                padding: 0.8rem;
                background: rgba(255,251,235,0.5);
                border-radius: 20px;
                margin-bottom: 0.5rem;
                backdrop-filter: blur(5px);
            }
            
            /* Compact sidebar */
            .sidebar-card {
                background: linear-gradient(135deg, #fff7ed, #fffbeb);
                border-radius: 16px;
                padding: 0.8rem;
                margin-bottom: 0.8rem;
                border: 1px solid #fde68a;
            }
            
            /* Compact agent cards */
            .agent-card {
                background: #fffbeb;
                border-radius: 10px;
                padding: 6px 10px;
                margin: 4px 0;
                border-left: 3px solid #f59e0b;
                color: #78350f;
                font-size: 0.85rem;
            }
            
            /* Compact input styling */
            .stTextInput > div > div > input {
                background: #fffbeb;
                border: 2px solid #fbbf24;
                border-radius: 25px;
                color: #78350f;
                padding: 10px 18px;
                font-size: 0.95rem;
            }
            
            /* Compact button styling */
            .stButton > button {
                background: linear-gradient(135deg, #f59e0b, #ea580c);
                color: white;
                border: none;
                border-radius: 25px;
                padding: 0.5rem 1.2rem;
                font-weight: 600;
                transition: all 0.2s;
                font-size: 0.9rem;
            }
            
            /* Hero section compact */
            .hero {
                text-align: center;
                padding: 1.2rem;
                background: linear-gradient(135deg, #fffbeb, #fef3c7);
                border-radius: 25px;
                margin-bottom: 1rem;
                border: 2px solid #fbbf24;
                box-shadow: 0 2px 10px rgba(0,0,0,0.05);
            }
            
            .hero h1 {
                font-size: 2rem;
                font-weight: 700;
                background: linear-gradient(135deg, #ea580c, #f59e0b);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin: 0;
            }
            
            .hero p {
                color: #78350f;
                margin-top: 0.3rem;
                font-size: 0.85rem;
            }
            
            /* Compact plan card */
            .plan-card {
                background: linear-gradient(135deg, #fff7ed, #fffbeb);
                border: 1px solid #fde68a;
                border-radius: 14px;
                padding: 0.8rem;
                margin: 0.4rem 0;
            }
            
            /* Compact metric card */
            .metric-card {
                background: rgba(255, 255, 255, 0.9);
                border: 1px solid #fde68a;
                border-radius: 14px;
                padding: 0.8rem;
                text-align: center;
            }
            
            .metric-value {
                font-size: 1.5rem;
                font-weight: 700;
                color: #ea580c;
            }
            
            .metric-label {
                font-size: 0.65rem;
                text-transform: uppercase;
                letter-spacing: 1px;
                color: #b45309;
            }
            
            /* Compact place card */
            .place-card {
                background: rgba(255, 255, 255, 0.9);
                border: 1px solid #fde68a;
                border-radius: 10px;
                padding: 0.6rem 0.8rem;
                margin-bottom: 0.4rem;
                font-size: 0.85rem;
            }
            
            /* Compact total banner */
            .total-banner {
                background: linear-gradient(135deg, #ea580c, #f59e0b);
                border-radius: 16px;
                padding: 1rem;
                text-align: center;
                margin: 1rem 0;
                color: white;
            }
            
            /* Reduce hr spacing */
            hr {
                margin: 0.8rem 0;
                border-color: #fde68a;
            }
            
            /* Compact expander */
            .streamlit-expanderHeader {
                font-size: 0.85rem;
                background: #fffbeb;
                border-radius: 10px;
            }
            
            /* Reduce column gap */
            .row-widget.stHorizontal {
                gap: 0.5rem;
            }
            
            /* Scrollbar */
            ::-webkit-scrollbar {
                width: 5px;
            }
            ::-webkit-scrollbar-track {
                background: #fef3c7;
            }
            ::-webkit-scrollbar-thumb {
                background: #f59e0b;
                border-radius: 3px;
            }
            
            /* Typing indicator */
            .typing {
                background: #fffbeb;
                padding: 10px 16px;
                border-radius: 20px;
                display: inline-block;
                margin: 6px 0;
            }
            
            .typing span {
                display: inline-block;
                width: 7px;
                height: 7px;
                border-radius: 50%;
                background: #f59e0b;
                margin: 0 2px;
                animation: typing 1.4s infinite;
            }
            
            @keyframes typing {
                0%, 60%, 100% { transform: translateY(0); }
                30% { transform: translateY(-8px); }
            }
            
            /* Compact suggestion card */
            .suggestion-card {
                background: rgba(245, 158, 11, 0.1);
                border: 1px solid #fbbf24;
                border-radius: 14px;
                padding: 0.8rem;
                transition: all 0.2s;
                cursor: pointer;
                margin: 0.3rem;
            }
            
            /* Reduce markdown spacing */
            .element-container {
                margin-bottom: 0.5rem !important;
            }
        </style>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def show_hero():
        """Display compact warm hero section"""
        st.markdown("""
        <div class="hero">
            <h1>✈️ VoyageAI</h1>
            <p>Your Intelligent Travel Companion with Context Memory</p>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def show_metric_card(label, value, subtitle):
        """Display a metric card"""
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
            <div style="font-size: 0.6rem; opacity: 0.7;">{subtitle}</div>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def show_total_banner(total):
        """Display total cost banner"""
        st.markdown(f"""
        <div class="total-banner">
            <div style="font-size: 0.7rem; letter-spacing: 2px; opacity: 0.9;">ESTIMATED TOTAL</div>
            <div style="font-size: 2.5rem; font-weight: 700;">₹{total:,}</div>
            <div style="font-size: 0.7rem; opacity: 0.9;">Includes travel, stay, and meals</div>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def show_place_card(name, place_type, rating=""):
        """Display a place card"""
        rating_star = f"⭐ {rating}" if rating else ""
        st.markdown(f"""
        <div class="place-card">
            <strong>{place_type} {name}</strong>
            <div style="font-size: 0.7rem; opacity: 0.7;">{rating_star}</div>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def show_restaurant_card(name, cuisine, price):
        """Display a restaurant card"""
        st.markdown(f"""
        <div class="place-card">
            <strong>{name}</strong>
            <div style="font-size: 0.7rem; opacity: 0.7;">{cuisine} · {price}</div>
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def show_travel_warning(message):
        """Display a travel warning"""
        st.markdown(f"""
        <div style="background: rgba(245, 158, 11, 0.12); border-left: 3px solid #f59e0b; padding: 0.5rem 0.8rem; border-radius: 8px; margin: 0.4rem 0; color: #78350f; font-size: 0.85rem;">
            ⚠️ {message}
        </div>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def show_suggestion_card(name, state, spot):
        """Display a suggestion card"""
        st.markdown(f"""
        <div class="suggestion-card">
            <strong>📍 {name}</strong>
            <div style="font-size: 0.65rem; color: #b45309;">{state}</div>
            <div style="font-size: 0.7rem; margin-top: 0.3rem;">{spot}</div>
        </div>
        """, unsafe_allow_html=True)