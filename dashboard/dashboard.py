# ============================================================
# dashboard.py — Point d'entrée principal
# ============================================================

import streamlit as st
import requests
import sys
import os

# Ajouter le dossier parent au path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# Imports des composants
from auth import est_connecte, afficher_page_connexion, deconnecter
from components.styles     import get_css
from components.header     import afficher_header, afficher_sidebar
from components.formulaire import afficher_formulaire
from components.resultats  import (afficher_resultats,
                                   afficher_ecran_accueil)
from components.historique import afficher_historique, afficher_statistiques

# ─── Config page ──────────────────────────────────────────
st.set_page_config(
    page_title="Amen Bank — Scoring de Crédit",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── Injection CSS ────────────────────────────────────────
st.markdown(get_css(), unsafe_allow_html=True)

API_URL = "http://localhost:8000"

def verifier_api():
    try:
        r = requests.get(f"{API_URL}/health", timeout=3)
        return r.status_code == 200
    except:
        return False

# ═══════════════════════════════════════════════════════════
# VÉRIFICATION AUTHENTIFICATION
# ═══════════════════════════════════════════════════════════
if not est_connecte():
    afficher_page_connexion()
    st.stop()

# ═══════════════════════════════════════════════════════════
# DASHBOARD PRINCIPAL (utilisateur connecté)
# ═══════════════════════════════════════════════════════════
api_ok = verifier_api()

# ── Header ────────────────────────────────────────────────
afficher_header(api_ok)

# ── Sidebar ───────────────────────────────────────────────
page = afficher_sidebar(
    nom        = st.session_state["nom"],
    prenom     = st.session_state["prenom"],
    role       = st.session_state["role"],
    email      = st.session_state["email"],
    heure      = st.session_state["heure_connexion"],
    deconnecter_fn = deconnecter
)

# ═══════════════════════════════════════════════════════════
# PAGE 1 : Analyse Client
# ═══════════════════════════════════════════════════════════
if page == "🔍 Analyse Client":
    col_form, col_result = st.columns([1, 1.2], gap="large")

    with col_form:
        donnees, analyser = afficher_formulaire()

    with col_result:
        st.markdown("""
        <p class="section-titre">📊 Résultat de l'Analyse</p>
        """, unsafe_allow_html=True)

        if not analyser:
            afficher_ecran_accueil()
        else:
            if not api_ok:
                st.error("❌ L'API est hors ligne ! Lancez api.py d'abord.")
            else:
                with st.spinner("🔄 Analyse en cours..."):
                    try:
                        response = requests.post(
                            f"{API_URL}/predict",
                            json=donnees, timeout=10
                        )
                        afficher_resultats(response.json())
                    except Exception as e:
                        st.error(f"❌ Erreur : {str(e)}")

# ═══════════════════════════════════════════════════════════
# PAGE 2 : Historique
# ═══════════════════════════════════════════════════════════
elif page == "📜 Historique":
    afficher_historique()

# ═══════════════════════════════════════════════════════════
# PAGE 3 : Statistiques
# ═══════════════════════════════════════════════════════════
elif page == "📊 Statistiques":
    afficher_statistiques()

# ─── Footer ───────────────────────────────────────────────
st.markdown("""
<div class="footer">
    🏦 <b>Amen Bank</b> — Scoring de Crédit par Intelligence Artificielle<br>
    Projet PFA — ENIT 2024/2025 | Modèle XGBoost | Explicabilité SHAP
</div>
""", unsafe_allow_html=True)