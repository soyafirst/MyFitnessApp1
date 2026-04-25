# nutrition.py
import streamlit as st
import random
from database import PLATS

def afficher_nutrition():
    # --- INITIALISATION (IMPORTANT) ---
    if 'mon_menu' not in st.session_state:
        st.session_state.mon_menu = []

    st.title("🥗 Mon Dashboard Nutrition")
    
    obj = st.number_input("Objectif quotidien (kcal)", value=2450)
    
    if st.button("🔄 Refresh le menu") or not st.session_state.mon_menu:
        # On pioche 3 plats (un de chaque type si possible)
        p = random.choice([x for x in PLATS if x["type"] == "Petit-déj"])
        d = random.choice([x for x in PLATS if x["type"] == "Déjeuner"])
        di = random.choice([x for x in PLATS if x["type"] == "Dîner"])
        st.session_state.mon_menu = [p, d, di]

    # --- CALCULS ---
    total_cal = sum(item['cal'] for item in st.session_state.mon_menu)
    
    # Barre de progression
    st.progress(min(total_cal / obj, 1.0))
    st.metric("Consommé", f"{total_cal} kcal", f"{total_cal - obj} delta")

    st.markdown("<br>", unsafe_allow_html=True)

    # --- AFFICHAGE DES CARTES STYLE PREMIUM ---
    for item in st.session_state.mon_menu:
        st.markdown(f"""
            <div class="meal-card">
                <small style="color: #FF5722; font-weight: bold;">{item['type'].upper()}</small>
                <h3 style="margin: 5px 0;">{item['nom']}</h3>
                <div style="display: flex; gap: 8px; margin: 10px 0;">
                    <span style="background: rgba(255, 87, 34, 0.2); color: #FF8A65; padding: 4px 10px; border-radius: 8px; font-size: 0.8em; border: 1px solid rgba(255, 87, 34, 0.3);">💪 {item['macros']['P']}g</span>
                    <span style="background: rgba(255, 152, 0, 0.2); color: #FFB74D; padding: 4px 10px; border-radius: 8px; font-size: 0.8em; border: 1px solid rgba(255, 152, 0, 0.3);">🍞 {item['macros']['G']}g</span>
                    <span style="background: rgba(156, 39, 176, 0.2); color: #CE93D8; padding: 4px 10px; border-radius: 8px; font-size: 0.8em; border: 1px solid rgba(156, 39, 176, 0.3);">🥑 {item['macros']['L']}g</span>
                </div>
                <div style="font-size: 0.9em; color: #bbb;">🔥 {item['cal']} kcal</div>
            </div>
        """, unsafe_allow_html=True)
        
        with st.expander("Détails & Recette"):
            st.write("**Ingrédients :**")
            for ing, qte in item['portions'].items():
                st.write(f"- {ing} : {qte}")
            st.write("**Préparation :**")
            for etape in item['recette']:
                st.write(f"👉 {etape}")