# ============================================================
# styles.py — CSS professionnel Amen Bank (Palette Bleu Marine)
# Charte : #003366 / #0055A4 / #E8F0F8 / #F5F7FA
# ============================================================

# Couleurs de la charte Amen Bank
BLEU_PRINCIPAL  = "#003366"
BLEU_SECONDAIRE = "#0055A4"
BLEU_CLAIR      = "#E8F0F8"
GRIS_TEXTE      = "#2C3E50"
GRIS_SECONDAIRE = "#7F8C8D"
GRIS_BORDURE    = "#D5DBDB"
FOND_GENERAL    = "#F5F7FA"
SUCCES          = "#27AE60"
ALERTE          = "#F39C12"
DANGER          = "#E74C3C"

def get_css(siege_b64: str) -> str:
    return f"""
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

      /* ══════════════════════════════════════════════════════════
         VARIABLES CSS — Charte Amen Bank
         ══════════════════════════════════════════════════════════ */
      :root {{
        --amen-principal: {BLEU_PRINCIPAL};
        --amen-secondaire: {BLEU_SECONDAIRE};
        --amen-clair: {BLEU_CLAIR};
        --fond-general: {FOND_GENERAL};
        --blanc: #FFFFFF;
        --gris-texte: {GRIS_TEXTE};
        --gris-secondaire: {GRIS_SECONDAIRE};
        --gris-bordure: {GRIS_BORDURE};
        --succes: {SUCCES};
        --alerte: {ALERTE};
        --danger: {DANGER};
        --radius: 6px;
        --radius-card: 10px;
        --shadow-card: 0 1px 4px rgba(0, 0, 0, 0.04);
        --transition: all 0.2s ease;
        --header-height: 0px !important;
      }}

      * {{
        font-family: 'Inter', 'Segoe UI', 'Roboto', sans-serif;
        box-sizing: border-box;
      }}

      /* ══════════════════════════════════════════════════════════
         MASQUAGE DÉFINITIF — Bande deploy, header, footer Streamlit
         ══════════════════════════════════════════════════════════ */
      header,
      header[data-testid="stHeader"],
      [data-testid="stHeader"],
      .stAppHeader,
      [data-testid="stDeployButton"],
      .stDeployButton,
      [data-testid="stToolbar"],
      [data-testid="stToolbarActions"],
      [data-testid="stDecoration"],
      #MainMenu,
      footer {{
        display: none !important;
        visibility: hidden !important;
        height: 0 !important;
        max-height: 0 !important;
        min-height: 0 !important;
        padding: 0 !important;
        margin: 0 !important;
        opacity: 0 !important;
        pointer-events: none !important;
        position: absolute !important;
        top: -9999px !important;
        left: -9999px !important;
      }}

      /* ══════════════════════════════════════════════════════════
         COULEUR GLOBALE DU TEXTE — Gris principal #2C3E50
         ══════════════════════════════════════════════════════════ */
      p, span, label, div, li, td, th,
      .stMarkdown, .stCaption, .stText,
      .stRadio label, .stCheckbox label,
      [data-testid="stMarkdownContainer"],
      [data-testid="stMarkdownContainer"] p,
      [data-testid="stWidgetLabel"] p,
      .stAlert p, .stAlert div,
      [data-testid="stDataFrame"] {{
        color: var(--gris-texte) !important;
      }}

      /* ══════════════════════════════════════════════════════════
         FOND GÉNÉRAL ET CONTENEUR PRINCIPAL
         ══════════════════════════════════════════════════════════ */
      .stApp {{
        background: var(--fond-general);
      }}

      .block-container {{
        padding-top: 0 !important;
        padding-bottom: 36px !important;
        padding-left: 40px !important;
        padding-right: 40px !important;
        max-width: 100% !important;
      }}

      @media (max-width: 768px) {{
        .block-container {{
          padding-left: 16px !important;
          padding-right: 16px !important;
        }}
      }}

      .main-content {{
        padding: 0;
      }}

      /* ══════════════════════════════════════════════════════════
         2. HEADER — Fond blanc, bordure #D5DBDB, titre #003366
         ══════════════════════════════════════════════════════════ */
      .top-header-clean {{
        background: var(--blanc);
        border-bottom: 1px solid var(--gris-bordure);
        padding: 16px 40px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
        margin-bottom: 20px;
        margin-left: -40px;
        margin-right: -40px;
      }}
      @media (max-width: 768px) {{
        .top-header-clean {{
          margin-left: -16px;
          margin-right: -16px;
          padding: 14px 16px;
        }}
      }}
      .top-header-content {{
        display: flex;
        align-items: center;
        gap: 20px;
      }}
      .top-header-logo {{
        height: 48px;
        width: auto;
        object-fit: contain;
      }}
      .top-header-text h1 {{
        font-size: 21px;
        font-weight: 600;
        color: var(--amen-principal) !important;
        margin: 0 0 2px 0;
        letter-spacing: -0.3px;
      }}
      .top-header-text p {{
        font-size: 13px;
        color: var(--gris-secondaire) !important;
        margin: 0;
      }}

      /* ══════════════════════════════════════════════════════════
         1. SIDEBAR — Fond blanc, bordure #D5DBDB, palette bleue
         ══════════════════════════════════════════════════════════ */
      [data-testid="stSidebar"] {{
        background: var(--blanc) !important;
        border-right: 1px solid var(--gris-bordure) !important;
        padding-top: 0 !important;
      }}
      [data-testid="stSidebar"] > div {{
        padding-top: 0 !important;
      }}

      /* Profil utilisateur dans la sidebar */
      .sidebar-user {{
        background: var(--blanc);
        border-bottom: 1px solid var(--gris-bordure);
        padding: 20px 18px 18px;
        margin-bottom: 12px;
      }}
      .sidebar-user-name {{
        color: var(--gris-texte) !important;
        font-size: 14px;
        font-weight: 600;
        margin: 10px 0 3px 0;
      }}
      .sidebar-user-role {{
        color: var(--gris-secondaire) !important;
        font-size: 11.5px;
      }}
      .sidebar-user-email {{
        color: var(--amen-secondaire) !important;
        font-size: 11px;
        margin-top: 2px;
      }}

      /* Section "Navigation" / "Session" */
      .nav-section {{
        padding: 10px 16px 4px 16px;
        font-size: 10.5px;
        font-weight: 700;
        color: var(--gris-secondaire);
        text-transform: uppercase;
        letter-spacing: 0.8px;
      }}

      /* Masquage des puces radio dans la sidebar */
      [data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child,
      [data-testid="stSidebar"] .stRadio label > div:first-child,
      [data-testid="stSidebar"] [data-baseweb="radio"] > div:first-child,
      [data-testid="stSidebar"] [data-testid="stRadio"] input[type="radio"],
      [data-testid="stSidebar"] .stRadio input[type="radio"] {{
        display: none !important;
        visibility: hidden !important;
        width: 0 !important;
        height: 0 !important;
        opacity: 0 !important;
      }}

      /* Items de navigation sidebar — Inactifs */
      [data-testid="stSidebar"] [data-testid="stRadio"] label,
      [data-testid="stSidebar"] .stRadio label {{
        display: flex !important;
        align-items: center !important;
        padding: 9px 14px !important;
        margin: 4px 10px !important;
        border-radius: var(--radius) !important;
        cursor: pointer !important;
        font-size: 13.5px !important;
        font-weight: 500 !important;
        color: var(--gris-secondaire) !important;
        background: var(--blanc) !important;
        border: 1px solid transparent !important;
        transition: var(--transition) !important;
      }}

      /* Items de navigation sidebar — Hover */
      [data-testid="stSidebar"] [data-testid="stRadio"] label:hover,
      [data-testid="stSidebar"] .stRadio label:hover {{
        background: var(--fond-general) !important;
        color: var(--amen-principal) !important;
      }}

      /* Items de navigation sidebar — Actif (Bleu, PAS vert) */
      [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked),
      [data-testid="stSidebar"] .stRadio label:has(input:checked) {{
        background: var(--amen-clair) !important;
        color: var(--amen-principal) !important;
        font-weight: 600 !important;
        border: 1px solid #c5d8ed !important;
        box-shadow: inset 3px 0 0 var(--amen-principal) !important;
      }}
      [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p,
      [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) span,
      [data-testid="stSidebar"] .stRadio label:has(input:checked) p,
      [data-testid="stSidebar"] .stRadio label:has(input:checked) span {{
        color: var(--amen-principal) !important;
      }}

      /* ══════════════════════════════════════════════════════════
         3. SECTIONS DU FORMULAIRE — Cartes blanches arrondies
         ══════════════════════════════════════════════════════════ */
      .saas-section-header {{
        font-size: 13px;
        font-weight: 600;
        color: var(--amen-principal) !important;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        margin: 20px 0 14px 0;
        padding-bottom: 8px;
        border-top: none !important;
        border-bottom: 2px solid var(--amen-clair);
      }}

      /* ══════════════════════════════════════════════════════════
         4. LABELS — #2C3E50, 14px, font-weight 500
         ══════════════════════════════════════════════════════════ */
      .stTextInput label, .stNumberInput label,
      .stSelectbox label, .stSlider label {{
        font-size: 14px !important;
        font-weight: 500 !important;
        color: var(--gris-texte) !important;
        margin-bottom: 6px !important;
      }}

      /* ══════════════════════════════════════════════════════════
         5. CHAMPS DE SAISIE — Fond blanc, bordure #D5DBDB
         ══════════════════════════════════════════════════════════ */
      .stTextInput input,
      .stNumberInput input,
      input[type="number"],
      [data-baseweb="input"] input {{
        background: var(--blanc) !important;
        border: 1px solid var(--gris-bordure) !important;
        border-radius: var(--radius) !important;
        font-size: 15px !important;
        color: var(--gris-texte) !important;
        padding: 10px 12px !important;
        height: 42px !important;
        outline: 0 !important;
        box-shadow: none !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
      }}

      .stTextInput input::placeholder,
      .stNumberInput input::placeholder,
      [data-baseweb="input"] input::placeholder {{
        color: #95A5A6 !important;
        opacity: 1 !important;
      }}

      .stTextInput input:focus,
      .stNumberInput input:focus,
      input[type="number"]:focus,
      [data-baseweb="input"] input:focus {{
        border-color: var(--amen-secondaire) !important;
        box-shadow: 0 0 0 3px rgba(0, 85, 164, 0.15) !important;
      }}

      /* ══════════════════════════════════════════════════════════
         6. BOUTONS +/- DES CHAMPS NUMÉRIQUES — Fond clair #F5F7FA
         ══════════════════════════════════════════════════════════ */
      .stNumberInput [data-testid="stNumberInputStepUp"],
      .stNumberInput [data-testid="stNumberInputStepDown"],
      .stNumberInput button,
      [data-baseweb="input"] button,
      button[kind="secondary"],
      .step-up, .step-down {{
        background: var(--fond-general) !important;
        background-color: var(--fond-general) !important;
        border: 1px solid var(--gris-bordure) !important;
        color: var(--amen-principal) !important;
        transition: var(--transition) !important;
      }}

      .stNumberInput [data-testid="stNumberInputStepUp"]:hover,
      .stNumberInput [data-testid="stNumberInputStepDown"]:hover,
      .stNumberInput button:hover,
      [data-baseweb="input"] button:hover {{
        background: var(--amen-clair) !important;
        background-color: var(--amen-clair) !important;
        border-color: var(--amen-secondaire) !important;
      }}

      .stNumberInput [data-testid="stNumberInputStepUp"] svg,
      .stNumberInput [data-testid="stNumberInputStepDown"] svg,
      .stNumberInput button svg,
      [data-baseweb="input"] button svg {{
        fill: var(--amen-principal) !important;
        color: var(--amen-principal) !important;
        stroke: var(--amen-principal) !important;
      }}

      /* Conteneur global NumberInput — bordure unifiée */
      .stNumberInput > div > div,
      .stNumberInput [data-baseweb="input"] {{
        border-color: var(--gris-bordure) !important;
        background: var(--blanc) !important;
      }}
      .stNumberInput [data-baseweb="input"]:focus-within {{
        border-color: var(--amen-secondaire) !important;
        box-shadow: 0 0 0 3px rgba(0, 85, 164, 0.15) !important;
      }}

      /* ══════════════════════════════════════════════════════════
         7. MENUS DÉROULANTS (select) — Fond blanc #FFFFFF (PAS NOIR)
         ══════════════════════════════════════════════════════════ */
      .stSelectbox > div > div,
      div[data-baseweb="select"] > div {{
        background: var(--blanc) !important;
        background-color: var(--blanc) !important;
        border: 1px solid var(--gris-bordure) !important;
        border-radius: var(--radius) !important;
        font-size: 15px !important;
        color: var(--gris-texte) !important;
        height: 42px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
      }}

      .stSelectbox > div > div:focus-within,
      div[data-baseweb="select"] > div:focus-within {{
        border-color: var(--amen-secondaire) !important;
        box-shadow: 0 0 0 3px rgba(0, 85, 164, 0.15) !important;
      }}

      /* Texte sélectionné visible dans le select fermé */
      .stSelectbox [data-baseweb="select"] span,
      .stSelectbox [data-baseweb="select"] div,
      div[data-baseweb="select"] span {{
        color: var(--gris-texte) !important;
      }}

      /* Flèche du select → bleu Amen */
      div[data-baseweb="select"] svg {{
        fill: var(--amen-secondaire) !important;
        color: var(--amen-secondaire) !important;
      }}

      /* Popover / liste d'options ouvertes */
      div[data-baseweb="popover"],
      div[data-baseweb="popover"] > div,
      div[data-baseweb="menu"],
      ul[role="listbox"] {{
        background-color: var(--blanc) !important;
        background: var(--blanc) !important;
        border: 1px solid var(--gris-bordure) !important;
        border-radius: 8px !important;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1) !important;
        padding: 4px !important;
      }}

      /* Options individuelles */
      ul[role="listbox"] li,
      li[role="option"],
      div[role="option"],
      [data-baseweb="menu"] li {{
        background-color: var(--blanc) !important;
        background: var(--blanc) !important;
        color: var(--gris-texte) !important;
        font-size: 14px !important;
        padding: 9px 12px !important;
        border-radius: 4px !important;
        margin: 2px 0 !important;
        transition: background-color 0.15s ease !important;
        cursor: pointer !important;
      }}
      ul[role="listbox"] li *,
      li[role="option"] *,
      div[role="option"] * {{
        color: var(--gris-texte) !important;
      }}

      /* Survol d'une option → fond bleu clair */
      ul[role="listbox"] li:hover,
      li[role="option"]:hover,
      div[role="option"]:hover {{
        background-color: var(--amen-clair) !important;
        background: var(--amen-clair) !important;
      }}

      /* Option sélectionnée → fond bleu principal, texte blanc */
      ul[role="listbox"] li[aria-selected="true"],
      li[role="option"][aria-selected="true"],
      div[role="option"][aria-selected="true"] {{
        background-color: var(--amen-principal) !important;
        background: var(--amen-principal) !important;
        color: var(--blanc) !important;
        font-weight: 600 !important;
      }}
      ul[role="listbox"] li[aria-selected="true"] *,
      li[role="option"][aria-selected="true"] * {{
        color: var(--blanc) !important;
      }}

      /* Tags natifs <select>/<option> */
      select {{
        background: var(--blanc) !important;
        color: var(--gris-texte) !important;
        border: 1px solid var(--gris-bordure) !important;
        border-radius: var(--radius) !important;
      }}
      select option {{
        background-color: var(--blanc) !important;
        color: var(--gris-texte) !important;
      }}
      select option:checked {{
        background-color: var(--amen-principal) !important;
        color: var(--blanc) !important;
      }}

      /* ══════════════════════════════════════════════════════════
         9. BOUTONS — Bleu marine #003366 (PAS vert vif)
         ══════════════════════════════════════════════════════════ */
      .stButton > button {{
        background: var(--amen-principal) !important;
        color: var(--blanc) !important;
        border: none !important;
        border-radius: var(--radius) !important;
        padding: 14px 32px !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        width: 100% !important;
        box-shadow: 0 1px 3px rgba(0, 51, 102, 0.15) !important;
        cursor: pointer !important;
        transition: var(--transition) !important;
      }}
      .stButton > button:hover {{
        background: var(--amen-secondaire) !important;
        box-shadow: 0 3px 8px rgba(0, 51, 102, 0.2) !important;
        transform: translateY(-1px);
      }}
      .stButton > button:active {{
        transform: translateY(0px);
        box-shadow: 0 1px 2px rgba(0, 51, 102, 0.1) !important;
      }}

      /* Bouton "Déconnexion" dans la sidebar — bleu marine */
      [data-testid="stSidebar"] .stButton > button {{
        background: var(--amen-principal) !important;
        color: var(--blanc) !important;
        padding: 10px 16px !important;
        font-size: 13px !important;
        border-radius: var(--radius) !important;
      }}
      [data-testid="stSidebar"] .stButton > button:hover {{
        background: #002244 !important;
      }}

      /* ══════════════════════════════════════════════════════════
         PANELS — Cartes blanches avec ombre douce
         ══════════════════════════════════════════════════════════ */
      .panel {{
        background: var(--blanc);
        border-radius: var(--radius-card);
        border: 1px solid var(--gris-bordure);
        padding: 24px;
        box-shadow: var(--shadow-card);
        margin-bottom: 20px;
      }}
      .panel-title {{
        font-size: 14px;
        font-weight: 600;
        color: var(--amen-principal) !important;
        margin-bottom: 16px;
        padding-bottom: 10px;
        border-bottom: 2px solid var(--amen-clair);
        display: flex;
        align-items: center;
        gap: 8px;
      }}

      /* Résultat — 4 niveaux de risque */
      .result-low {{
        background: #F0FDF4;
        border: 1.5px solid #86EFAC;
        border-radius: var(--radius-card);
        padding: 20px;
        text-align: center;
      }}
      .result-medium {{
        background: #FFFBEB;
        border: 1.5px solid #FCD34D;
        border-radius: var(--radius-card);
        padding: 20px;
        text-align: center;
      }}
      .result-high {{
        background: #FEF2F2;
        border: 1.5px solid #FCA5A5;
        border-radius: var(--radius-card);
        padding: 20px;
        text-align: center;
      }}
      .result-veryhigh {{
        background: #450a0a;
        border: 1.5px solid #7f1d1d;
        border-radius: var(--radius-card);
        padding: 20px;
        text-align: center;
        color: white;
      }}
      .result-label {{
        font-size: 13px;
        font-weight: 500;
        margin-bottom: 4px;
        color: var(--gris-texte);
      }}
      .result-pct {{
        font-size: 40px;
        font-weight: 700;
        line-height: 1.1;
        color: #111;
      }}
      .result-decision {{
        font-size: 14px;
        font-weight: 600;
        margin-top: 8px;
        color: var(--gris-texte);
      }}

      /* ══════════════════════════════════════════════════════════
         BLOC DÉCISION 3 ZONES
         ══════════════════════════════════════════════════════════ */
      .decision-card {{
        border-radius: var(--radius-card);
        padding: 24px 28px;
        margin-bottom: 24px;
        box-shadow: var(--shadow-card);
        transition: var(--transition);
      }}
      .decision-card:hover {{
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
      }}

      .decision-card.zone-accord {{
        background-color: #d5f5e3 !important;
        border: 2px solid {SUCCES} !important;
      }}
      .decision-card.zone-accord .decision-text-color {{
        color: #1e8449 !important;
      }}
      .decision-card.zone-revue {{
        background-color: #fdebd0 !important;
        border: 2px solid {ALERTE} !important;
      }}
      .decision-card.zone-revue .decision-text-color {{
        color: #b9770e !important;
      }}
      .decision-card.zone-refus {{
        background-color: #fadbd8 !important;
        border: 2px solid {DANGER} !important;
      }}
      .decision-card.zone-refus .decision-text-color {{
        color: #922b21 !important;
      }}

      .decision-header {{
        display: flex;
        align-items: center;
        gap: 16px;
        margin-bottom: 18px;
      }}
      .decision-icon-badge {{
        font-size: 36px;
        line-height: 1;
        flex-shrink: 0;
      }}
      .decision-title-area h2 {{
        margin: 0 !important;
        font-size: 22px !important;
        font-weight: 800 !important;
        letter-spacing: -0.3px !important;
      }}
      .decision-title-area p {{
        margin: 4px 0 0 0 !important;
        font-size: 13.5px !important;
        font-weight: 500 !important;
        line-height: 1.4 !important;
      }}
      .decision-score-block {{
        display: flex;
        align-items: baseline;
        gap: 12px;
        margin-bottom: 6px;
      }}
      .decision-score-number {{
        font-size: 42px;
        font-weight: 800;
        line-height: 1;
        letter-spacing: -1px;
      }}
      .decision-score-subtitle {{
        font-size: 13.5px;
        font-weight: 600;
      }}
      .decision-thresholds-bar {{
        font-size: 12px;
        font-weight: 600;
        margin-bottom: 18px;
      }}

      /* Jauge horizontale 3 segments */
      .decision-gauge-container {{
        position: relative;
        width: 100%;
        margin-top: 14px;
        margin-bottom: 8px;
      }}
      .decision-gauge-track {{
        display: flex;
        width: 100%;
        height: 18px;
        border-radius: 9px;
        overflow: hidden;
        box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.15);
      }}
      .gauge-segment-vert {{
        background-color: {SUCCES};
        height: 100%;
      }}
      .gauge-segment-orange {{
        background-color: {ALERTE};
        height: 100%;
      }}
      .gauge-segment-rouge {{
        background-color: {DANGER};
        height: 100%;
      }}
      .decision-gauge-cursor {{
        position: absolute;
        top: -10px;
        transform: translateX(-50%);
        display: flex;
        flex-direction: column;
        align-items: center;
        z-index: 10;
        transition: left 0.4s ease;
      }}
      .cursor-tag {{
        background: var(--amen-principal);
        color: var(--blanc) !important;
        font-size: 10.5px;
        font-weight: 700;
        padding: 2px 6px;
        border-radius: 4px;
        white-space: nowrap;
        margin-bottom: 1px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.25);
      }}
      .cursor-arrow {{
        width: 0;
        height: 0;
        border-left: 5px solid transparent;
        border-right: 5px solid transparent;
        border-top: 6px solid var(--amen-principal);
      }}
      .cursor-line {{
        width: 2.5px;
        height: 24px;
        background-color: var(--amen-principal);
        box-shadow: 0 0 2px rgba(255, 255, 255, 0.9);
      }}
      .decision-gauge-labels {{
        position: relative;
        width: 100%;
        height: 24px;
        margin-top: 8px;
        font-size: 11px;
        font-weight: 600;
      }}
      .gauge-label-0 {{
        position: absolute;
        left: 0;
      }}
      .gauge-label-accept {{
        position: absolute;
        left: 8%;
        transform: translateX(-50%);
      }}
      .gauge-label-reject {{
        position: absolute;
        left: 62%;
        transform: translateX(-50%);
      }}
      .gauge-label-100 {{
        position: absolute;
        right: 0;
      }}

      /* ══════════════════════════════════════════════════════════
         FOOTER
         ══════════════════════════════════════════════════════════ */
      .dash-footer {{
        background: var(--blanc);
        border-top: 1px solid var(--gris-bordure);
        padding: 16px 40px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 36px;
        margin-left: -40px;
        margin-right: -40px;
      }}
      @media (max-width: 768px) {{
        .dash-footer {{
          margin-left: -16px;
          margin-right: -16px;
          padding: 14px 16px;
        }}
      }}
      .dash-footer-left {{
        font-size: 12px;
        color: var(--gris-secondaire);
      }}
      .dash-footer-right {{
        font-size: 11.5px;
        color: #95A5A6;
      }}

      .stAlert {{ border-radius: var(--radius) !important; }}
    </style>
    """