# ============================================================
# header.py — Header + Sidebar professionnels Amen Bank
# Palette bleu marine : #003366 / #0055A4 / #E8F0F8
# ============================================================

import streamlit as st
from assets.images_b64 import LOGO_B64

def afficher_hero():
    """En-tête épuré — fond blanc, titre bleu marine #003366"""
    st.markdown(f"""
    <div class="top-header-clean">
      <div class="top-header-content">
        <img class="top-header-logo" src="data:image/jpeg;base64,{LOGO_B64}" />
        <div class="top-header-text">
          <h1>Système d'Évaluation de Crédit</h1>
          <p>Amen Bank — Analyse de solvabilité et aide à la décision</p>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)


def afficher_sidebar(nom, prenom, role, email, heure, deconnecter_fn):
    """Sidebar avec profil utilisateur — avatar bleu clair, nom gris, email bleu"""
    with st.sidebar:
        initiales = f"{prenom[0] if prenom else 'U'}{nom[0] if nom else 'B'}".upper()
        st.markdown(f"""
        <div class="sidebar-user">
          <div style="
            width:40px; height:40px; border-radius:50%;
            background:#E8F0F8;
            display:flex; align-items:center;
            justify-content:center;
            font-size:15px; font-weight:700; color:#003366;
            border: 1.5px solid #c5d8ed;
          ">{initiales}</div>
          <div class="sidebar-user-name">{prenom} {nom}</div>
          <div class="sidebar-user-role">{role}</div>
          <div class="sidebar-user-email">{email}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(
            "<div class='nav-section'>Navigation</div>",
            unsafe_allow_html=True
        )

        page = st.radio(
            "",
            options=[
                "Analyse client",
                "Historique",
                "Statistiques"
            ],
            label_visibility="collapsed"
        )

        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
        st.markdown(
            "<div class='nav-section'>Session</div>",
            unsafe_allow_html=True
        )
        st.caption(f"Connecté depuis {heure}")

        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
        if st.button("Déconnexion", use_container_width=True):
            deconnecter_fn()

        st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)
        st.markdown("""
        <div style="padding:10px 16px; font-size:11px; color:#95A5A6; text-align:center;">
          Amen Bank © 2025
        </div>
        """, unsafe_allow_html=True)

    return page