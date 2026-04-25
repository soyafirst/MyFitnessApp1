# vision.py
import streamlit as st
import google.generativeai as genai
from PIL import Image
import json

# Remplace par ta clé
genai.configure(api_key="AIzaSyDotZJrdx3h-H9Jgt2eqxDvYP3hbj02Spk")

def scanner_plat():
    st.title("📸 Scanneur de Repas IA")
    
    img_file = st.camera_input("Prends ton assiette en photo")

    if img_file:
        img = Image.open(img_file)
        with st.spinner("L'IA analyse tes macros..."):
            model = genai.GenerativeModel('gemini-1.5-flash')
            
            # On demande à l'IA de répondre sous un format que le code comprend (JSON)
            prompt = """
            Analyse cette photo. Réponds UNIQUEMENT sous format JSON avec cette structure :
            {
                "nom": "nom du plat",
                "cal": 500,
                "macros": {"P": 30, "G": 50, "L": 15},
                "portions": {"Aliment 1": "100g", "Aliment 2": "50g"},
                "recette": ["étape 1", "étape 2"]
            }
            """
            
            response = model.generate_content([prompt, img])
            
            try:
                # Nettoyage de la réponse pour extraire le JSON
                data = json.loads(response.text.replace('```json', '').replace('```', ''))
                
                # Affichage des résultats style "Orange"
                st.markdown(f"### 🥗 {data['nom']}")
                col1, col2, col3 = st.columns(3)
                col1.metric("Prot", f"{data['macros']['P']}g")
                col2.metric("Gluc", f"{data['macros']['G']}g")
                col3.metric("Lip", f"{data['macros']['L']}g")
                
                # Bouton pour enregistrer
                if st.button("💾 Enregistrer dans mes favoris"):
                    if 'favoris_ia' not in st.session_state:
                        st.session_state.favoris_ia = []
                    st.session_state.favoris_ia.append(data)
                    st.success("Plat ajouté à ta bibliothèque !")
                    
            except:
                st.error("L'IA n'a pas pu structurer les données. Réessaie avec une photo plus claire.")