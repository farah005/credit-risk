
import streamlit as st
import os
from PIL import Image

VERT_AMEN = "#00A651"
BLEU_AMEN = "#0070B8"

def afficher_header(api_ok: bool):
    """
    Affiche le header avec logo, titre et statut API
    """
    col_logo, col_titre, col_statut = st.columns([1, 4, 1])

    with col_logo:
        logo_path = os.path.join(
            os.path.dirname(__file__), "..", "assets", "logo.jpg"
        )
        if os.path.exists(logo_path):
            st.image(Image.open(logo_path), width=110)

    with col_titre:
        st.markdown(f"""
        <div style="padding:8px 0;">
            <h1 style="color:{VERT_AMEN}; margin:0; font-size:30px;">
                🏦 Scoring de Crédit — Amen Bank
            </h1>
            <p style="color:{BLEU_AMEN}; margin:4px 0 0 0; font-size:15px;">
                <b>Système d'Aide à la Décision</b> par Intelligence Artificielle
            </p>
            <p style="color:#888; font-size:12px; margin:2px 0 0 0;">
                Modèle XGBoost | Explicabilité SHAP | Projet PFA — ENIT
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col_statut:
        if api_ok:
            st.success("🟢 API active")
        else:
            st.error("🔴 API hors ligne")

    st.markdown("---")


def afficher_sidebar(nom, prenom, role, email, heure, deconnecter_fn):
    """
    Affiche la sidebar avec les infos de l'utilisateur connecté
    """
    with st.sidebar:
        # Logo dans sidebar
        logo_path = os.path.join(
            os.path.dirname(__file__), "..", "assets", "logo.jpg"
        )
        if os.path.exists(logo_path):
            st.image(Image.open(logo_path), width=150)

        st.markdown("---")

        # Carte utilisateur
        st.markdown(f"""
        <div class="user-card">
            <p style="font-size:28px; margin:0;">👤</p>
            <p style="font-size:16px; font-weight:bold; margin:5px 0;">
                {prenom} {nom}
            </p>
            <p style="font-size:12px; margin:0; opacity:0.9;">
                {role}
            </p>
            <p style="font-size:11px; margin:5px 0 0 0; opacity:0.8;">
                🕐 Connecté à {heure}
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <p style="font-size:11px; color:#888; text-align:center;">
            📧 {email}
        </p>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # Navigation
        st.markdown("### 📌 Navigation")
        page = st.radio(
            "",
            options=["🔍 Analyse Client",
                     "📜 Historique",
                     "📊 Statistiques"],
            label_visibility="collapsed"
        )

        st.markdown("---")

        # Bouton déconnexion
        if st.button("🚪 Se déconnecter", use_container_width=True):
            deconnecter_fn()

        return page