

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import requests

VERT_AMEN = "#00A651"
BLEU_AMEN = "#0070B8"
API_URL   = "http://localhost:8000"

def afficher_historique():
    st.markdown("""
    <p class="section-titre">📜 Historique des Analyses</p>
    """, unsafe_allow_html=True)

    try:
        r    = requests.get(f"{API_URL}/historique", timeout=3)
        data = r.json()

        if not data.get("data"):
            st.info("📭 Aucune analyse effectuée pour le moment.")
            return

        df = pd.DataFrame(data["data"])
        st.success(f"📊 Total : **{data['total_predictions']}** analyses")
        st.dataframe(df, use_container_width=True, hide_index=True)

        # Graphiques
        if "niveau_risque" in df.columns:
            col1, col2 = st.columns(2)

            with col1:
                counts  = df["niveau_risque"].value_counts()
                fig_pie = px.pie(
                    values=counts.values, names=counts.index,
                    title="Répartition des niveaux de risque",
                    color_discrete_map={
                        "FAIBLE"     : "#28a745",
                        "MOYEN"      : "#ffc107",
                        "ÉLEVÉ"      : "#dc3545",
                        "TRÈS ÉLEVÉ" : "#8B0000"
                    }
                )
                st.plotly_chart(fig_pie, use_container_width=True)

            with col2:
                if "probabilite_defaut" in df.columns:
                    fig_hist = px.histogram(
                        df, x="probabilite_defaut", nbins=15,
                        title="Distribution des probabilités",
                        color_discrete_sequence=[VERT_AMEN]
                    )
                    st.plotly_chart(fig_hist, use_container_width=True)

    except Exception as e:
        st.error(f"❌ Impossible de charger l'historique : {e}")


def afficher_statistiques():
    st.markdown("""
    <p class="section-titre">📊 Statistiques Globales</p>
    """, unsafe_allow_html=True)

    try:
        r     = requests.get(f"{API_URL}/statistiques", timeout=3)
        stats = r.json()

        if "message" in stats:
            st.info("📭 Aucune donnée disponible.")
            return

        # Métriques
        c1, c2, c3, c4, c5 = st.columns(5)
        for col, titre, val, couleur in [
            (c1, "Total",       stats['total_analyses'],   VERT_AMEN),
            (c2, "Faible",      stats['risque_faible'],    "#28a745"),
            (c3, "Moyen",       stats['risque_moyen'],     "#ffc107"),
            (c4, "Élevé",       stats['risque_eleve'] +
                                stats['risque_tres_eleve'],"#dc3545"),
            (c5, "Taux Refus",  f"{stats['taux_refus']}%", "#8B0000")
        ]:
            with col:
                st.markdown(f"""
                <div class="carte" style="border-top-color:{couleur};">
                    <h3>{titre}</h3>
                    <h2 style="color:{couleur};">{val}</h2>
                </div>
                """, unsafe_allow_html=True)

        # Graphique en barres des niveaux
        niveaux = ["Faible", "Moyen", "Élevé", "Très Élevé"]
        valeurs = [
            stats['risque_faible'],
            stats['risque_moyen'],
            stats['risque_eleve'],
            stats['risque_tres_eleve']
        ]
        couleurs_bar = ["#28a745", "#ffc107", "#dc3545", "#8B0000"]

        fig = go.Figure(go.Bar(
            x=niveaux, y=valeurs,
            marker_color=couleurs_bar,
            text=valeurs, textposition='outside'
        ))
        fig.update_layout(
            title="Distribution des niveaux de risque",
            height=350,
            paper_bgcolor="white",
            plot_bgcolor="#f8f9fa"
        )
        st.plotly_chart(fig, use_container_width=True)

    except Exception as e:
        st.error(f"❌ Impossible de charger les statistiques : {e}")