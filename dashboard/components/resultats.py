

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import os
from PIL import Image

VERT_AMEN = "#00A651"
BLEU_AMEN = "#0070B8"

def creer_jauge(probabilite: float):
    couleur = (
        "#28a745" if probabilite < 0.25 else
        "#ffc107" if probabilite < 0.50 else
        "#dc3545" if probabilite < 0.75 else
        "#8B0000"
    )
    fig = go.Figure(go.Indicator(
        mode  = "gauge+number",
        value = probabilite * 100,
        title = {'text': "Probabilité de Défaut (%)",
                 'font': {'size': 15}},
        number= {'suffix': '%', 'font': {'size': 34, 'color': couleur}},
        gauge = {
            'axis'  : {'range': [0, 100]},
            'bar'   : {'color': couleur, 'thickness': 0.3},
            'steps' : [
                {'range': [0,  25], 'color': '#d4edda'},
                {'range': [25, 50], 'color': '#fff3cd'},
                {'range': [50, 75], 'color': '#f8d7da'},
                {'range': [75,100], 'color': '#f5c6cb'}
            ],
            'threshold': {
                'line' : {'color': 'black', 'width': 3},
                'thickness': 0.8, 'value': 50
            }
        }
    ))
    fig.update_layout(
        height=280,
        margin=dict(t=60, b=10, l=20, r=20),
        paper_bgcolor="white"
    )
    return fig

def creer_graphique_shap(explication: list):
    variables = [e['variable']    for e in explication]
    valeurs   = [e['valeur_shap'] for e in explication]
    couleurs  = ['#e74c3c' if v > 0 else '#2ecc71' for v in valeurs]

    fig = go.Figure(go.Bar(
        x=valeurs, y=variables,
        orientation='h',
        marker_color=couleurs,
        text=[f"{v:+.3f}" for v in valeurs],
        textposition='outside'
    ))
    fig.update_layout(
        title="🔍 Variables ayant influencé la décision (SHAP)",
        xaxis_title="Impact (+ = augmente risque | - = diminue risque)",
        height=300,
        margin=dict(t=50, b=40, l=180, r=80),
        paper_bgcolor="white",
        plot_bgcolor="#f8f9fa"
    )
    fig.add_vline(x=0, line_width=2, line_color="black")
    return fig

def afficher_resultats(resultat: dict):
    """
    Affiche tous les résultats de la prédiction
    """
    prob   = resultat['probabilite_defaut']
    niveau = resultat['niveau_risque']

    # ── Jauge ─────────────────────────────────────────────
    st.plotly_chart(creer_jauge(prob), use_container_width=True)

    # ── Décision ──────────────────────────────────────────
    css = (
        "res-faible"     if prob < 0.25 else
        "res-moyen"      if prob < 0.50 else
        "res-eleve"      if prob < 0.75 else
        "res-tres-eleve"
    )
    emoji = (
        "✅" if prob < 0.25 else
        "⚠️" if prob < 0.50 else
        "❌" if prob < 0.75 else
        "🚫"
    )

    st.markdown(f"""
    <div class="{css}">
        <h2>{emoji} {niveau}</h2>
        <p style="font-size:16px; margin:5px 0;">
            {resultat['decision']}
        </p>
        <p style="font-size:26px; font-weight:bold; margin:10px 0;">
            Probabilité de défaut : {prob*100:.1f}%
        </p>
        <p style="font-size:13px; color:#666;">
            {resultat.get('comparaison', '')}
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Graphique SHAP ────────────────────────────────────
    st.plotly_chart(
        creer_graphique_shap(resultat['explication_shap']),
        use_container_width=True
    )

    # ── Tableau SHAP ──────────────────────────────────────
    st.markdown("**🔍 Détail des variables :**")
    df_shap = pd.DataFrame(resultat['explication_shap'])
    df_shap.columns = ['Variable', 'Valeur SHAP', 'Impact']
    st.dataframe(df_shap, use_container_width=True, hide_index=True)

def afficher_ecran_accueil():
    """
    Affiche l'écran d'accueil avant analyse
    """
    siege_path = os.path.join(
        os.path.dirname(__file__), "..", "assets", "siege.jpg"
    )
    if os.path.exists(siege_path):
        st.image(
            Image.open(siege_path),
            use_container_width=True,
            caption="Amen Bank — Le Partenaire de votre Succès"
        )

    st.markdown(f"""
    <div style="background:white; border-radius:12px;
                padding:25px; text-align:center;
                border: 2px dashed {VERT_AMEN}; margin-top:15px;">
        <h2 style="color:{VERT_AMEN};">🏦</h2>
        <h3 style="color:#555;">Prêt à analyser</h3>
        <p style="color:#888;">
            Remplissez le formulaire et cliquez sur
            <b>"Analyser le risque"</b>
        </p>
    </div>
    """, unsafe_allow_html=True)