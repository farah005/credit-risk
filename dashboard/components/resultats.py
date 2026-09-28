# ============================================================
# resultats.py — Résultats professionnels avec Décision 3 zones
# Palette bleu marine : #003366 / #0055A4 / #E8F0F8
# ============================================================

import streamlit as st
import plotly.graph_objects as go
import pandas as pd

# Couleurs sobres de la charte Amen Bank
BLEU_PRINCIPAL  = "#003366"
BLEU_SECONDAIRE = "#0055A4"
BLEU_CLAIR      = "#E8F0F8"
SUCCES          = "#27AE60"
DANGER          = "#E74C3C"


def afficher_bloc_decision_3zones(resultat: dict):
    """
    Composant visuel du bloc de décision à 3 zones
    - Zone Accord  : p <= T_accept → fond #d5f5e3, bordure #27AE60
    - Zone Revue   : T_accept < p < T_reject → fond #fdebd0, bordure #F39C12
    - Zone Refus   : p >= T_reject → fond #fadbd8, bordure #E74C3C
    """
    prob = float(resultat.get('probabilite_defaut', 0.0))
    t_accept = float(resultat.get('T_accept', 0.08))
    t_reject = float(resultat.get('T_reject', 0.62))

    if prob <= t_accept:
        titre = "Accord Automatique"
        message = "Le profil présente un risque faible. Le crédit peut être accordé."
        icone = "✅"
        classe_zone = "zone-accord"
    elif prob < t_reject:
        titre = "Revue Humaine Requise"
        message = "Dossier intermédiaire. Analyse complémentaire recommandée par un analyste."
        icone = "⚠️"
        classe_zone = "zone-revue"
    else:
        titre = "Refus Automatique"
        message = "Le profil présente un risque trop élevé. Le dossier est refusé."
        icone = "❌"
        classe_zone = "zone-refus"

    pct_text = f"{prob * 100:.1f}%"
    seuil_text = f"Seuil accord : {t_accept * 100:.1f}% | Seuil refus : {t_reject * 100:.1f}%"

    w_vert = t_accept * 100
    w_orange = (t_reject - t_accept) * 100
    w_rouge = (1.0 - t_reject) * 100
    cursor_left = min(max(prob * 100, 1.0), 99.0)

    html_code = f"""
    <div class="decision-card {classe_zone}">
      <div class="decision-header">
        <div class="decision-icon-badge">{icone}</div>
        <div class="decision-title-area decision-text-color">
          <h2>{titre}</h2>
          <p>{message}</p>
        </div>
      </div>

      <div class="decision-score-block decision-text-color">
        <span class="decision-score-number">{pct_text}</span>
        <span class="decision-score-subtitle">Probabilité de défaut estimée par le modèle</span>
      </div>

      <div class="decision-thresholds-bar decision-text-color">
        {seuil_text}
      </div>

      <div class="decision-gauge-container">
        <div class="decision-gauge-cursor" style="left: {cursor_left:.2f}%;">
          <div class="cursor-tag">{pct_text}</div>
          <div class="cursor-arrow"></div>
          <div class="cursor-line"></div>
        </div>
        <div class="decision-gauge-track">
          <div class="gauge-segment-vert" style="width: {w_vert:.2f}%;"></div>
          <div class="gauge-segment-orange" style="width: {w_orange:.2f}%;"></div>
          <div class="gauge-segment-rouge" style="width: {w_rouge:.2f}%;"></div>
        </div>
      </div>

      <div class="decision-gauge-labels decision-text-color">
        <span class="gauge-label-0">0%</span>
        <span class="gauge-label-accept">{t_accept * 100:.1f}% (Accord)</span>
        <span class="gauge-label-reject">{t_reject * 100:.1f}% (Refus)</span>
        <span class="gauge-label-100">100%</span>
      </div>
    </div>
    """
    st.markdown(html_code, unsafe_allow_html=True)


def creer_donut(probabilite: float):
    """Donut chart — palette Amen Bank"""
    pct    = round(probabilite * 100, 1)
    reste  = 100 - pct
    couleur = (
        SUCCES     if probabilite < 0.25 else
        "#F39C12"  if probabilite < 0.50 else
        DANGER     if probabilite < 0.75 else
        "#7F1D1D"
    )
    label_niveau = (
        "Risque Faible"     if probabilite < 0.25 else
        "Risque Modéré"     if probabilite < 0.50 else
        "Risque Élevé"      if probabilite < 0.75 else
        "Risque Très Élevé"
    )

    fig = go.Figure()
    fig.add_trace(go.Pie(
        values=[100], hole=0.72,
        marker_colors=["#F0F2F5"],
        textinfo="none", hoverinfo="skip", showlegend=False
    ))
    fig.add_trace(go.Pie(
        values=[pct, reste], hole=0.72,
        marker_colors=[couleur, "rgba(0,0,0,0)"],
        textinfo="none", hoverinfo="skip", showlegend=False, sort=False
    ))
    fig.add_annotation(
        text=f"<b>{pct}%</b>", x=0.5, y=0.55,
        font=dict(size=34, color=BLEU_PRINCIPAL, family="Inter"),
        showarrow=False
    )
    fig.add_annotation(
        text=label_niveau, x=0.5, y=0.38,
        font=dict(size=12, color="#7F8C8D", family="Inter"),
        showarrow=False
    )
    fig.update_layout(
        height=240, margin=dict(t=10, b=10, l=10, r=10),
        paper_bgcolor="white", plot_bgcolor="white", showlegend=False
    )
    return fig


def creer_shap_barh(explication: list):
    """Graphique SHAP horizontal — couleurs sobres"""
    variables = []
    valeurs   = []
    for e in explication:
        var = e['variable']
        var = var.replace("loan_grade_", "Grade ")
        var = var.replace("loan_intent_", "Objet: ")
        var = var.replace("person_home_ownership_", "Logement: ")
        var = var.replace("cb_person_default_on_file_", "Défaut ant.: ")
        var = var.replace("loan_percent_income", "% revenu/prêt")
        var = var.replace("loan_int_rate", "Taux d'intérêt")
        var = var.replace("loan_amnt", "Montant prêt")
        var = var.replace("person_income", "Revenu")
        var = var.replace("person_age", "Âge")
        var = var.replace("person_emp_length", "Ancienneté emploi")
        var = var.replace("debt_to_income", "Taux endettement")
        var = var.replace("cb_person_cred_hist_length", "Hist. crédit")
        variables.append(var)
        valeurs.append(e['valeur_shap'])

    couleurs = [DANGER if v > 0 else SUCCES for v in valeurs]
    textes   = [f"{v:+.3f}" for v in valeurs]

    fig = go.Figure(go.Bar(
        x=valeurs, y=variables, orientation='h',
        marker_color=couleurs, marker_line_width=0,
        text=textes, textposition='outside',
        textfont=dict(size=11, color="#2C3E50")
    ))
    fig.update_layout(
        height=280, margin=dict(t=16, b=16, l=160, r=60),
        paper_bgcolor="white", plot_bgcolor="white",
        xaxis=dict(
            showgrid=True, gridcolor="#F0F2F5",
            zeroline=True, zerolinecolor="#95A5A6", zerolinewidth=1.5,
            tickfont=dict(size=10, color="#95A5A6")
        ),
        yaxis=dict(tickfont=dict(size=11, color="#2C3E50"))
    )
    return fig


def afficher_resultats(resultat: dict):
    # ── Bloc décisionnel 3 zones en tête ──
    afficher_bloc_decision_3zones(resultat)

    prob = resultat['probabilite_defaut']

    # ── Donut + Indicateurs ──
    col_donut, col_details = st.columns([1, 1.4])

    with col_donut:
        st.markdown("""
        <div class="panel" style="padding:16px 20px;">
          <div class="panel-title">Répartition du risque global</div>
        """, unsafe_allow_html=True)
        st.plotly_chart(
            creer_donut(prob),
            use_container_width=True,
            config={"displayModeBar": False}
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with col_details:
        st.markdown(f"""
        <div class="panel" style="height:100%; display:flex; flex-direction:column; justify-content:center;">
          <div class="panel-title">Indicateurs de solvabilité</div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px; margin-top:8px;">
            <div style="background:#F0FDF4; border:1px solid #BBF7D0; border-radius:10px; padding:16px; text-align:center;">
              <div style="font-size:12px; color:#166534; font-weight:600; text-transform:uppercase;">
                Probabilité Bon Payeur
              </div>
              <div style="font-size:26px; font-weight:800; color:#15803D; margin-top:4px;">
                {resultat['probabilite_bon_payeur']*100:.1f}%
              </div>
            </div>
            <div style="background:#FEF2F2; border:1px solid #FECACA; border-radius:10px; padding:16px; text-align:center;">
              <div style="font-size:12px; color:#991B1B; font-weight:600; text-transform:uppercase;">
                Probabilité de Défaut
              </div>
              <div style="font-size:26px; font-weight:800; color:#DC2626; margin-top:4px;">
                {prob*100:.1f}%
              </div>
            </div>
          </div>
          <div style="margin-top:16px; padding:12px 14px; background:#E8F0F8; border-left:3px solid #0055A4;
                      border-radius:6px; font-size:12.5px; color:#2C3E50;">
            ℹ️ {resultat.get('comparaison', 'Analyse calculée à partir du modèle de scoring XGBoost.')}
          </div>
        </div>
        """, unsafe_allow_html=True)

    # ── SHAP — Explicabilité ──
    st.markdown("""
    <div class="panel">
      <div class="panel-title">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none"
             stroke="#0055A4" stroke-width="2">
          <circle cx="11" cy="11" r="8"/>
          <path d="m21 21-4.35-4.35"/>
        </svg>
        Facteurs d'influence (Interprétabilité SHAP)
      </div>
    """, unsafe_allow_html=True)

    col_chart, col_legende = st.columns([2, 1])
    with col_chart:
        st.plotly_chart(
            creer_shap_barh(resultat['explication_shap']),
            use_container_width=True,
            config={"displayModeBar": False}
        )
    with col_legende:
        st.markdown(f"""
        <div style="padding:16px 0;">
          <div style="display:flex; align-items:center; gap:8px; margin-bottom:10px;">
            <div style="width:12px; height:12px; border-radius:2px; background:{DANGER};"></div>
            <span style="font-size:12px; color:#2C3E50;">Augmente le risque</span>
          </div>
          <div style="display:flex; align-items:center; gap:8px;">
            <div style="width:12px; height:12px; border-radius:2px; background:{SUCCES};"></div>
            <span style="font-size:12px; color:#2C3E50;">Diminue le risque</span>
          </div>
          <div style="margin-top:20px; padding:12px; background:#E8F0F8; border-radius:8px;">
            <div style="font-size:11px; color:#7F8C8D; margin-bottom:8px;">
              Facteur le plus impactant
            </div>
        """, unsafe_allow_html=True)

        if resultat['explication_shap']:
            top = resultat['explication_shap'][0]
            direction = "hausse" if top['valeur_shap'] > 0 else "baisse"
            st.markdown(f"""
            <div style="font-size:12px; font-weight:600; color:#2C3E50;">
              {top['variable'][:24]}
            </div>
            <div style="font-size:11px; color:#7F8C8D;">
              impact en {direction} du risque
            </div>
            """, unsafe_allow_html=True)

        st.markdown("</div></div>", unsafe_allow_html=True)

    # Tableau SHAP
    df_s = pd.DataFrame(resultat['explication_shap'])
    df_s.columns = ['Variable', 'Score SHAP', 'Impact']
    df_s['Score SHAP'] = df_s['Score SHAP'].map(lambda x: f"{x:+.4f}")
    st.dataframe(df_s, use_container_width=True, hide_index=True)

    st.markdown("</div>", unsafe_allow_html=True)


def afficher_ecran_accueil():
    st.markdown(f"""
    <div class="panel" style="text-align:center; padding:40px;">
      <div style="width:56px; height:56px; border-radius:50%;
                  background:#E8F0F8; display:flex;
                  align-items:center; justify-content:center;
                  margin:0 auto 16px auto;">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none"
             stroke="#0055A4" stroke-width="2">
          <path d="M9 19v-6a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v6
                   a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2zm0 0V9
                   a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v10m-6 0
                   a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2m0 0V5
                   a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v14
                   a2 2 0 0 1-2 2h-2a2 2 0 0 1-2-2z"/>
        </svg>
      </div>
      <div style="font-size:16px; font-weight:600; color:#003366; margin-bottom:8px;">
        Remplissez le formulaire
      </div>
      <div style="font-size:13px; color:#7F8C8D; max-width:320px; margin:0 auto;">
        Saisissez les informations du client et cliquez sur
        <b style="color:#003366;">Analyser le risque</b> pour obtenir la prédiction.
      </div>
    </div>
    """, unsafe_allow_html=True)
