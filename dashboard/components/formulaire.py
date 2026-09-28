# ============================================================
# formulaire.py — Formulaire professionnel Amen Bank
# Palette bleu marine : #003366 / #0055A4 / #E8F0F8
# ============================================================

import streamlit as st

def afficher_formulaire():
    # ══════════════════════════════════════════════════════════
    # SECTION 1 : INFORMATIONS DU CLIENT
    # ══════════════════════════════════════════════════════════

    st.markdown(
        "<div class='saas-section-header'>INFORMATIONS DU CLIENT</div>",
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        prenom_client = st.text_input(
            "Prénom du client",
            value="",
            placeholder="ex: Aycha"
        )
        revenu = st.number_input(
            "Revenu annuel brut ($)",
            min_value=1000,
            max_value=10_000_000,
            value=None,
            step=1000,
            placeholder="ex: 45000"
        )
    with col2:
        nom_client = st.text_input(
            "Nom du client",
            value="",
            placeholder="ex: Boulila"
        )
        anciennete = st.number_input(
            "Ancienneté d'emploi (ans)",
            min_value=0,
            max_value=60,
            value=None,
            step=1,
            placeholder="ex: 5"
        )
    with col3:
        age = st.number_input(
            "Âge (ans)",
            min_value=18,
            max_value=100,
            value=None,
            placeholder="ex: 35"
        )
        proprietaire = st.selectbox(
            "Situation du logement",
            ["RENT", "OWN", "MORTGAGE", "OTHER"],
            index=None,
            placeholder="-- Sélectionner le statut --",
            format_func=lambda x: {
                "RENT"    : "Locataire",
                "OWN"     : "Propriétaire",
                "MORTGAGE": "Crédit immobilier en cours",
                "OTHER"   : "Autre situation"
            }.get(x, x)
        )

    # ══════════════════════════════════════════════════════════
    # SECTION 2 : DÉTAILS DU PRÊT
    # ══════════════════════════════════════════════════════════
    st.markdown(
        "<div class='saas-section-header'>DÉTAILS ET CONDITIONS DU PRÊT</div>",
        unsafe_allow_html=True
    )

    col_l1, col_l2 = st.columns(2)
    with col_l1:
        montant = st.number_input(
            "Montant demandé ($)",
            min_value=500,
            max_value=500_000,
            value=None,
            step=500,
            placeholder="ex: 10000"
        )
        but = st.selectbox(
            "Objet du prêt",
            ["PERSONAL","EDUCATION","MEDICAL",
             "VENTURE","HOMEIMPROVEMENT","DEBTCONSOLIDATION"],
            index=None,
            placeholder="-- Sélectionner l'objet du prêt --",
            format_func=lambda x: {
                "PERSONAL"         : "Personnel",
                "EDUCATION"        : "Études / Formation",
                "MEDICAL"          : "Frais médicaux",
                "VENTURE"          : "Projet entrepreneurial",
                "HOMEIMPROVEMENT"  : "Rénovation du logement",
                "DEBTCONSOLIDATION": "Consolidation de dettes"
            }.get(x, x)
        )

    with col_l2:
        taux = st.number_input(
            "Taux d'intérêt (%)",
            min_value=1.0,
            max_value=30.0,
            value=None,
            step=0.1,
            placeholder="ex: 12.5"
        )
        grade = st.selectbox(
            "Grade attribué",
            ["A","B","C","D","E","F","G"],
            index=None,
            placeholder="-- Sélectionner le grade --",
            help="A = Meilleure notation → G = Notation la plus risquée"
        )

    # ══════════════════════════════════════════════════════════
    # SECTION 3 : HISTORIQUE CRÉDIT
    # ══════════════════════════════════════════════════════════
    st.markdown(
        "<div class='saas-section-header'>HISTORIQUE DU CRÉDIT & RISQUE</div>",
        unsafe_allow_html=True
    )

    col_h1, col_h2, col_h3 = st.columns(3)
    with col_h1:
        hist = st.number_input(
            "Historique crédit (ans)",
            min_value=0,
            max_value=40,
            value=None,
            step=1,
            placeholder="ex: 4"
        )
    with col_h2:
        defaut = st.selectbox(
            "Défaut de paiement antérieur",
            ["N", "Y"],
            index=None,
            placeholder="-- Sélectionner le statut --",
            format_func=lambda x: "Non (aucun défaut antérieur)" if x == "N" else "Oui (défaut déjà enregistré)"
        )
    with col_h3:
        # ── 8. ENCADRÉ RATIO — fond bleu clair #E8F0F8, bordure gauche #0055A4 ──
        if montant is not None and revenu is not None and revenu > 0:
            pct_calc = round(montant / revenu, 4)
            st.markdown(f"""
            <div style="background:#E8F0F8; border-left:3px solid #0055A4;
                        border-radius:6px; padding:10px 14px; margin-top:22px;">
              <span style="font-size:12px; font-weight:600; color:#2C3E50;">
                ℹ️ Ratio Prêt / Revenu :
              </span>
              <span style="font-size:16px; font-weight:700; color:#003366; margin-left:6px;">
                {pct_calc * 100:.1f}%
              </span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="background:#E8F0F8; border-left:3px solid #0055A4;
                        border-radius:6px; padding:10px 14px; margin-top:22px;
                        font-size:13px; color:#2C3E50;">
              ℹ️ Ratio calculé après saisie du revenu et montant.
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

    # ── 9. BOUTON FINAL — fond bleu marine #003366 ──
    col_btn, _ = st.columns([1.2, 2])
    with col_btn:
        analyser = st.button("Analyser le risque de crédit", use_container_width=True)

    # ── Vérification des données saisies ───────────────────────
    donnees = None
    client_info = {
        "nom": nom_client.strip() if nom_client else "",
        "prenom": prenom_client.strip() if prenom_client else ""
    }

    if analyser:
        champs_manquants = []
        if not prenom_client: champs_manquants.append("Prénom du client")
        if not nom_client: champs_manquants.append("Nom du client")
        if age is None: champs_manquants.append("Âge")
        if revenu is None: champs_manquants.append("Revenu annuel")
        if anciennete is None: champs_manquants.append("Ancienneté d'emploi")
        if proprietaire is None: champs_manquants.append("Situation du logement")
        if montant is None: champs_manquants.append("Montant du prêt")
        if taux is None: champs_manquants.append("Taux d'intérêt")
        if but is None: champs_manquants.append("Objet du prêt")
        if grade is None: champs_manquants.append("Grade")
        if hist is None: champs_manquants.append("Historique crédit")
        if defaut is None: champs_manquants.append("Défaut antérieur")

        if champs_manquants:
            st.warning(
                f"⚠️ Veuillez renseigner tous les champs obligatoires avant de lancer l'analyse. "
                f"Champs manquants : {', '.join(champs_manquants)}."
            )
            analyser = False
        else:
            pct = round(montant / revenu, 4) if revenu > 0 else 0.0
            donnees = {
                "person_age"               : float(age),
                "person_income"            : float(revenu),
                "person_emp_length"        : float(anciennete),
                "loan_amnt"                : float(montant),
                "loan_int_rate"            : float(taux),
                "loan_percent_income"      : float(pct),
                "cb_person_cred_hist_length": float(hist),
                "person_home_ownership"    : proprietaire,
                "loan_intent"              : but,
                "loan_grade"               : grade,
                "cb_person_default_on_file": defaut
            }

    return donnees, analyser, client_info