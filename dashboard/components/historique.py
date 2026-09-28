# ============================================================
# historique.py — Historique et statistiques
# ============================================================

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import requests

API_URL = "http://localhost:8000"
VERT    = "#00A651"
BLEU    = "#0070B8"

COULEURS_RISQUE = {
    "FAIBLE"     : "#22C55E",
    "MOYEN"      : "#F59E0B",
    "ÉLEVÉ"      : "#EF4444",
    "TRÈS ÉLEVÉ" : "#7F1D1D"
}

def afficher_historique():
    st.markdown("""
    <div class="panel">
      <div class="panel-title">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none"
             stroke="#00A651" stroke-width="2">
          <path d="M12 8v4l3 3m6-3a9 9 0 1 1-18 0 9 9 0 0 1 18 0z"/>
        </svg>
        Historique des analyses
      </div>
    """, unsafe_allow_html=True)

    try:
        r    = requests.get(f"{API_URL}/historique", timeout=3)
        data = r.json()

        if not data.get("data"):
            st.info("Aucune analyse enregistrée pour le moment.")
            st.markdown("</div>", unsafe_allow_html=True)
            return

        df = pd.DataFrame(data["data"])
        st.markdown(f"""
        <div style="font-size:13px; color:#6B7280; margin-bottom:12px;">
          {data['total_predictions']} analyse(s) enregistrée(s)
        </div>
        """, unsafe_allow_html=True)

        table_style = (
            df.style
            .set_properties(
                **{
                    "background-color": "#FFFFFF",
                    "color": "#1F2937",
                    "border-color": "#E2E8F0",
                    "font-size": "12px"
                }
            )
            .set_table_styles([
                {
                    "selector": "th",
                    "props": [
                        ("background-color", "#F1F5F9"),
                        ("color", "#334155"),
                        ("font-weight", "600")
                    ]
                },
                {
                    "selector": "tr:nth-child(even)",
                    "props": [("background-color", "#F8FAFC")]
                }
            ])
        )
        st.dataframe(table_style, use_container_width=True, hide_index=True)

        if "niveau_risque" in df.columns:
            col1, col2 = st.columns(2)
            with col1:
                counts = df["niveau_risque"].value_counts()
                fig = go.Figure(go.Pie(
                    labels=counts.index,
                    values=counts.values,
                    hole=0.55,
                    marker_colors=[
                        COULEURS_RISQUE.get(n, "#9CA3AF")
                        for n in counts.index
                    ],
                    textinfo="percent+label",
                    textfont_size=11
                ))
                fig.update_layout(
                    title=dict(
                        text="Répartition des risques",
                        font=dict(size=13, color="#111")
                    ),
                    height=260,
                    margin=dict(t=40,b=10,l=10,r=10),
                    paper_bgcolor="white",
                    showlegend=False
                )
                st.plotly_chart(
                    fig, use_container_width=True,
                    config={"displayModeBar": False}
                )

            with col2:
                if "probabilite_defaut" in df.columns:
                    fig2 = px.histogram(
                        df, x="probabilite_defaut",
                        nbins=15,
                        color_discrete_sequence=[VERT]
                    )
                    fig2.update_traces(
                        marker_line_width=0
                    )
                    fig2.update_layout(
                        title=dict(
                            text="Distribution des probabilités",
                            font=dict(size=13, color="#111")
                        ),
                        xaxis_title="Probabilité de défaut",
                        yaxis_title="Clients",
                        height=260,
                        margin=dict(t=40,b=40,l=40,r=10),
                        paper_bgcolor="white",
                        plot_bgcolor="white",
                        bargap=0.08
                    )
                    fig2.update_xaxes(
                        showgrid=True, gridcolor="#F3F4F6"
                    )
                    fig2.update_yaxes(
                        showgrid=True, gridcolor="#F3F4F6"
                    )
                    st.plotly_chart(
                        fig2, use_container_width=True,
                        config={"displayModeBar": False}
                    )

    except Exception as e:
        st.error(f"Impossible de charger l'historique : {e}")

    st.markdown("</div>", unsafe_allow_html=True)


def afficher_statistiques():
    st.markdown("""
    <div class="panel">
      <div class="panel-title">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none"
             stroke="#00A651" stroke-width="2">
          <path d="M18 20V10M12 20V4M6 20v-6"/>
        </svg>
        Statistiques globales
      </div>
    """, unsafe_allow_html=True)

    try:
        r     = requests.get(f"{API_URL}/statistiques", timeout=3)
        stats = r.json()

        if "message" in stats:
            st.info("Aucune donnée disponible.")
            st.markdown("</div>", unsafe_allow_html=True)
            return

        # KPI cards
        cols = st.columns(5)
        kpis = [
            ("Total",        stats['total_analyses'],
             VERT, "analyses"),
            ("Risque faible", stats['risque_faible'],
             "#22C55E", "clients"),
            ("Risque moyen",  stats['risque_moyen'],
             "#F59E0B", "clients"),
            ("Risque élevé",
             stats['risque_eleve'] + stats['risque_tres_eleve'],
             "#EF4444", "clients"),
            ("Taux de refus", f"{stats['taux_refus']}%",
             "#7F1D1D", "des dossiers")
        ]
        for col, (label, val, color, sub) in zip(cols, kpis):
            with col:
                st.markdown(f"""
                <div class="kpi-card"
                     style="border-left-color:{color};">
                  <div class="kpi-label">{label}</div>
                  <div class="kpi-value"
                       style="color:{color};">{val}</div>
                  <div class="kpi-sub">{sub}</div>
                </div>
                """, unsafe_allow_html=True)

        # Bar chart
        st.markdown(
            "<div style='height:20px'></div>",
            unsafe_allow_html=True
        )
        niveaux = ["Faible","Moyen","Élevé","Très élevé"]
        vals    = [
            stats['risque_faible'],
            stats['risque_moyen'],
            stats['risque_eleve'],
            stats['risque_tres_eleve']
        ]
        colors  = ["#22C55E","#F59E0B","#EF4444","#7F1D1D"]

        fig = go.Figure(go.Bar(
            x            = niveaux,
            y            = vals,
            marker_color = colors,
            marker_line_width = 0,
            text         = vals,
            textposition = "outside",
            textfont     = dict(size=12, color="#374151")
        ))
        fig.update_layout(
            title=dict(
                text="Distribution des niveaux de risque",
                font=dict(size=13, color="#111")
            ),
            height=300,
            margin=dict(t=40, b=20, l=20, r=20),
            paper_bgcolor="white",
            plot_bgcolor="white",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="#F3F4F6")
        )
        st.plotly_chart(
            fig, use_container_width=True,
            config={"displayModeBar": False}
        )

    except Exception as e:
        st.error(f"Impossible de charger les statistiques : {e}")

    st.markdown("</div>", unsafe_allow_html=True)
