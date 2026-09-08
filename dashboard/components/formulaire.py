

import streamlit as st

VERT_AMEN = "#00A651"

def afficher_formulaire():
    """
    Affiche le formulaire de saisie des données client
    Retourne un tuple (données_client, bouton_analyser)
    """
    st.markdown("""
    <p class="section-titre">📋 Informations du Client</p>
    """, unsafe_allow_html=True)

    # ── Informations personnelles ──────────────────────────
    with st.expander("👤 Informations personnelles", expanded=True):
        age = st.slider("Âge du client",
                        min_value=18, max_value=100, value=30)

        revenu = st.number_input(
            "Revenu annuel ($)",
            min_value=1000, max_value=10000000,
            value=45000, step=1000
        )

        anciennete = st.slider(
            "Ancienneté dans l'emploi (années)",
            min_value=0, max_value=60, value=5
        )

        proprietaire = st.selectbox(
            "Situation logement",
            options=["RENT", "OWN", "MORTGAGE", "OTHER"],
            format_func=lambda x: {
                "RENT"    : "🏠 Locataire",
                "OWN"     : "🏡 Propriétaire",
                "MORTGAGE": "🏦 Crédit immobilier",
                "OTHER"   : "📋 Autre"
            }[x]
        )

    # ── Informations du prêt ───────────────────────────────
    with st.expander("💰 Informations du prêt", expanded=True):
        montant_pret = st.number_input(
            "Montant du prêt ($)",
            min_value=500, max_value=500000,
            value=10000, step=500
        )

        taux_interet = st.slider(
            "Taux d'intérêt (%)",
            min_value=5.0, max_value=25.0,
            value=12.5, step=0.1
        )

        but_pret = st.selectbox(
            "But du prêt",
            options=["PERSONAL", "EDUCATION", "MEDICAL",
                     "VENTURE", "HOMEIMPROVEMENT",
                     "DEBTCONSOLIDATION"],
            format_func=lambda x: {
                "PERSONAL"         : "👤 Personnel",
                "EDUCATION"        : "🎓 Éducation",
                "MEDICAL"          : "🏥 Médical",
                "VENTURE"          : "💼 Venture",
                "HOMEIMPROVEMENT"  : "🏠 Amélioration logement",
                "DEBTCONSOLIDATION": "💳 Consolidation dettes"
            }[x]
        )

        grade = st.select_slider(
            "Grade du prêt",
            options=["A", "B", "C", "D", "E", "F", "G"],
            value="B",
            help="A = meilleur profil → G = plus risqué"
        )

    # ── Historique crédit ──────────────────────────────────
    with st.expander("📂 Historique crédit", expanded=True):
        hist_length = st.slider(
            "Ancienneté historique crédit (années)",
            min_value=0, max_value=40, value=4
        )

        defaut_passe = st.radio(
            "A déjà fait défaut ?",
            options=["N", "Y"],
            format_func=lambda x: "✅ Non" if x == "N" else "❌ Oui",
            horizontal=True
        )

    # ── Calcul automatique ────────────────────────────────
    pct_revenu = round(montant_pret / revenu, 4) if revenu > 0 else 0

    st.info(f"📊 **% revenu consacré au prêt :** {pct_revenu*100:.1f}%")

    # Indicateur de risque préliminaire
    risque_prelim = 0
    if grade in ["E", "F", "G"]  : risque_prelim += 2
    if pct_revenu > 0.5          : risque_prelim += 2
    if taux_interet > 18         : risque_prelim += 1
    if defaut_passe == "Y"       : risque_prelim += 2

    if risque_prelim >= 4:
        st.warning("⚠️ Profil potentiellement risqué détecté")
    elif risque_prelim >= 2:
        st.info("ℹ️ Profil modéré — Analyse recommandée")
    else:
        st.success("✅ Profil a priori favorable")

    st.markdown("<br>", unsafe_allow_html=True)

    analyser = st.button(
        "🔍 ANALYSER LE RISQUE DU CLIENT",
        use_container_width=True
    )

    # Données à retourner
    donnees = {
        "person_age"               : float(age),
        "person_income"            : float(revenu),
        "person_emp_length"        : float(anciennete),
        "loan_amnt"                : float(montant_pret),
        "loan_int_rate"            : float(taux_interet),
        "loan_percent_income"      : float(pct_revenu),
        "cb_person_cred_hist_length": float(hist_length),
        "person_home_ownership"    : proprietaire,
        "loan_intent"              : but_pret,
        "loan_grade"               : grade,
        "cb_person_default_on_file": defaut_passe
    }

    return donnees, analyser