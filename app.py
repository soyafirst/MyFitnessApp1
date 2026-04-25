# app.py
import streamlit as st
from nutrition import afficher_nutrition
from muscu import afficher_muscu
from courses import afficher_courses
from vision import scanner_plat

# 1. Configuration de la fenêtre (Centered pour le look mobile)
st.set_page_config(page_title="My Fitness App", layout="centered", page_icon="🔥")

# 2. Design Premium "Orange & Dark Glass"
st.markdown("""
    <style>
    /* Fond dégradé sombre */
    .stApp {
        background: radial-gradient(circle at top left, #1f1f1f, #000000);
        color: #f0f0f0;
    }
    
    /* Menu latéral flouté */
    [data-testid="stSidebar"] {
        background-color: rgba(20, 20, 20, 0.8);
        backdrop-filter: blur(12px);
        border-right: 1px solid #333;
    }

    /* Titres avec dégradé de feu */
    h1, h2, h3 {
        background: -webkit-linear-gradient(#FF9800, #FF5722);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -1px;
        font-weight: 800 !important;
    }

    /* Cartes Glassmorphism */
    .meal-card, .train-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 20px;
        border-radius: 20px;
        margin-bottom: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }

    /* Boutons Sportifs */
    .stButton>button {
        background: linear-gradient(90deg, #FF5722, #FF9800);
        color: white;
        border-radius: 12px;
        border: none;
        padding: 12px 20px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: 0.3s;
        box-shadow: 0 4px 15px rgba(255, 87, 34, 0.3);
    }
    
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 6px 20px rgba(255, 87, 34, 0.5);
        color: white;
    }

    /* Barre de progression orange */
    .stProgress > div > div > div > div {
        background-image: linear-gradient(to right, #FF9800 , #FF5722);
    }

    /* Input Numbers stylisés */
    div[data-baseweb="input"] {
        background-color: #1e1e1e;
        border-radius: 10px;
        border: 1px solid #333;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Menu latéral
st.sidebar.title("⚡ COACH IA")
st.sidebar.markdown("<br>", unsafe_allow_html=True)
page = st.sidebar.radio(
    "Navigation", 
    ["🏠 Dashboard", "📸 Scanneur IA", "🏋️ Musculation", "🛒 Liste de Courses"]
)

# 4. Router
st.markdown("<br>", unsafe_allow_html=True) # Un peu d'espace en haut

if page == "🏠 Dashboard":
    afficher_nutrition()

elif page == "📸 Scanneur IA":
    scanner_plat()

elif page == "🏋️ Musculation":
    afficher_muscu()

elif page == "🛒 Liste de Courses":
    afficher_courses()

# Footer
st.sidebar.markdown("---")
st.sidebar.caption("💪 Version Premium • 2024")