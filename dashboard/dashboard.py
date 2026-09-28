# ============================================================
# dashboard.py — Dashboard professionnel Amen Bank
# ============================================================

import streamlit as st
import requests
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from auth import est_connecte, afficher_page_connexion, deconnecter
from assets.images_b64 import SIEGE_B64
from components.styles     import get_css
from components.header     import afficher_hero, afficher_sidebar
from components.formulaire import afficher_formulaire
from components.resultats  import afficher_resultats, afficher_ecran_accueil
from components.historique import afficher_historique, afficher_statistiques

# ─── Config ───────────────────────────────────────────────
st.set_page_config(
    page_title="Scoring de Crédit — Amen Bank",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://localhost:8000"

def verifier_api():
    try:
        return requests.get(f"{API_URL}/health", timeout=2).status_code == 200
    except:
        return False

# ═══════════════════════════════════════════════════════════
# AUTHENTIFICATION
# ═══════════════════════════════════════════════════════════
if not est_connecte():
    afficher_page_connexion()
    st.stop()

# ═══════════════════════════════════════════════════════════
# DASHBOARD (utilisateur connecté)
# ═══════════════════════════════════════════════════════════

# ── CSS global ────────────────────────────────────────────
st.markdown(get_css(SIEGE_B64), unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────
page = afficher_sidebar(
    nom            = st.session_state["nom"],
    prenom         = st.session_state["prenom"],
    role           = st.session_state["role"],
    email          = st.session_state["email"],
    heure          = st.session_state["heure"],
    deconnecter_fn = deconnecter
)

# ── Hero banner ───────────────────────────────────────────
afficher_hero()

# ── Contenu principal ─────────────────────────────────────
st.markdown(
    "<div class='main-content'>",
    unsafe_allow_html=True
)

api_ok = verifier_api()
if not api_ok:
    st.warning("L'API est hors ligne. Lancez api.py pour activer les prédictions.")

# ═══════════════════════════════════════════════════════════
# PAGE 1 — Analyse client
# ═══════════════════════════════════════════════════════════
if page == "Analyse client":
    # ── Formulaire en pleine largeur (sections horizontales) ──
    donnees, analyser, client_info = afficher_formulaire()

    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)

    # ── Résultat de l'analyse, affiché après le formulaire ──
    titre_client = ""
    if client_info["prenom"] or client_info["nom"]:
        titre_client = f' — {client_info["prenom"]} {client_info["nom"]}'.strip()

    st.markdown(f"""
    <div class="panel-title" style="
      font-size:14px; font-weight:600; color:#111;
      margin-bottom:16px; padding-bottom:12px;
      border-bottom:1px solid #F3F4F6;">
      Résultat de l'analyse{titre_client}
    </div>
    """, unsafe_allow_html=True)

    if not analyser:
        afficher_ecran_accueil()
    elif not api_ok:
        st.error("API hors ligne — impossible d'analyser.")
    else:
        with st.spinner("Analyse en cours..."):
            try:
                r = requests.post(
                    f"{API_URL}/predict",
                    json=donnees, timeout=10
                )
                afficher_resultats(r.json())
            except Exception as e:
                st.error(f"Erreur : {e}")

# ═══════════════════════════════════════════════════════════
# PAGE 2 — Historique
# ═══════════════════════════════════════════════════════════
elif page == "Historique":
    afficher_historique()

# ═══════════════════════════════════════════════════════════
# PAGE 3 — Statistiques
# ═══════════════════════════════════════════════════════════
elif page == "Statistiques":
    afficher_statistiques()

# ── Footer ────────────────────────────────────────────────
st.markdown("</div>", unsafe_allow_html=True)
st.markdown("""
<div class="dash-footer">
  <div class="dash-footer-left">
    Amen Bank — Espace Décisionnel de Crédit
  </div>
  <div class="dash-footer-right">
    © 2025 Amen Bank
  </div>
</div>
""", unsafe_allow_html=True)