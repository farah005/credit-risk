# ============================================================
# auth.py — Authentification Amen Bank avec SQLite
# ============================================================

import streamlit as st
import streamlit.components.v1 as components
import hashlib
import sqlite3
import os
import re
from datetime import datetime
from assets.images_b64 import LOGO_B64, SIEGE_B64

DOMAINE = "amenbank.com.tn"
DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            email     TEXT UNIQUE NOT NULL,
            nom       TEXT NOT NULL,
            prenom    TEXT NOT NULL,
            role      TEXT NOT NULL,
            password  TEXT NOT NULL,
            created   TEXT NOT NULL
        )
    """)
    admin_hash = hashlib.sha256("AmenBank2024".encode()).hexdigest()
    c.execute("""
        INSERT OR IGNORE INTO users (email, nom, prenom, role, password, created)
        VALUES (?, ?, ?, ?, ?, ?)
    """, ("admin@amenbank.com.tn", "Admin", "Système",
          "Administrateur", admin_hash,
          datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

def hash_pw(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()

def email_valide(email: str) -> bool:
    email = email.strip().lower()
    pattern = r'^[a-zA-Z0-9._%+-]+@amenbank\.com\.tn$'
    return bool(re.match(pattern, email))

def get_user(email: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE email=?", (email.strip().lower(),))
    row = c.fetchone()
    conn.close()
    if row:
        return {"id": row[0], "email": row[1], "nom": row[2],
                "prenom": row[3], "role": row[4]}
    return None

def verifier_identifiants(email: str, password: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE email=?", (email.strip().lower(),))
    row = c.fetchone()
    conn.close()
    if row and row[5] == hash_pw(password):
        return {"email": row[1], "nom": row[2],
                "prenom": row[3], "role": row[4]}
    return None

def creer_compte(email, nom, prenom, role, password):
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("""
            INSERT INTO users (email, nom, prenom, role, password, created)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (email.strip().lower(), nom, prenom, role,
              hash_pw(password),
              datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        conn.commit()
        conn.close()
        return True, "Compte créé avec succès."
    except sqlite3.IntegrityError:
        return False, "Cet email est déjà utilisé."
    except Exception as e:
        return False, str(e)

def est_connecte():
    return st.session_state.get("connecte", False)

def deconnecter():
    for k in ["connecte","email","nom","prenom","role","heure"]:
        st.session_state.pop(k, None)
    st.rerun()

def afficher_page_connexion():
    init_db()

    css_content = """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

      * { box-sizing: border-box; font-family: 'Inter', 'Segoe UI', sans-serif; }

      :root {
        --amen-principal: #003366;
        --amen-secondaire: #0055A4;
        --amen-clair: #E8F0F8;
        --gris-bordure: #D5DBDB;
        --gris-texte: #2C3E50;
        --header-height: 0px !important;
      }

      /* ── Fond d'écran siège Amen Bank ── */
      .stApp {
        background-image: url("data:image/jpeg;base64,{SIEGE_B64}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
      }

      /* ── Masquage définitif deploy / header / footer ── */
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
      footer {
        display: none !important;
        visibility: hidden !important;
        height: 0 !important;
        max-height: 0 !important;
        padding: 0 !important;
        margin: 0 !important;
        opacity: 0 !important;
        pointer-events: none !important;
        position: absolute !important;
        top: -9999px !important;
        left: -9999px !important;
      }

      .block-container {
        padding: 0 !important;
        max-width: 100% !important;
        position: relative;
        z-index: 1;
      }

      .form-container {
        width: 100%;
        max-width: 440px;
        background-color: #fff;
        border: 1px solid var(--gris-bordure);
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
        border-radius: 10px;
        box-sizing: border-box;
        padding: 28px 36px 24px;
        margin: 0 auto;
      }

      .auth-logo {
        text-align: center;
        margin-bottom: 12px;
      }
      .auth-logo img {
        width: 210px;
        height: auto;
        object-fit: contain;
      }

      .title {
        text-align: center;
        font-family: 'Inter', sans-serif;
        margin: 5px 0 6px 0;
        font-size: 26px;
        font-weight: 800;
        color: var(--amen-principal);
      }

      .sub-title {
        text-align: center;
        margin: 0;
        margin-bottom: 20px;
        font-size: 11px;
        color: #7F8C8D;
        font-family: 'Inter', sans-serif;
      }

      .stRadio > div {
        display: flex;
        justify-content: center;
        gap: 16px;
        margin-bottom: 16px;
      }
      .stRadio label {
        font-weight: 600 !important;
        color: #475569 !important;
        cursor: pointer;
      }

      /* ── Labels blancs pour contraste sur fond siège ── */
      .stTextInput label, .stSelectbox label {
        align-self: flex-start !important;
        color: #ffffff !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        margin-bottom: 6px !important;
      }

      /* ── Champs login — fond sombre, texte blanc, focus bleu ── */
      .stTextInput > div > div > input {
        border-radius: 6px !important;
        padding: 10px 12px !important;
        width: 100% !important;
        height: 42px !important;
        border: 1.5px solid #4a5568 !important;
        background-color: #2c2c2c !important;
        outline: none !important;
        color: #ffffff !important;
        font-size: 15px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
      }

      .stTextInput > div > div > input::placeholder {
        color: #95A5A6 !important;
        opacity: 1 !important;
      }

      .stTextInput > div > div > input:focus {
        border-color: var(--amen-secondaire) !important;
        box-shadow: 0 0 0 3px rgba(0, 85, 164, 0.25) !important;
        background-color: #2c2c2c !important;
        color: #ffffff !important;
      }

      /* ── Selectbox login — fond sombre, texte blanc ── */
      .stSelectbox > div > div {
        border-radius: 6px !important;
        background-color: #2c2c2c !important;
        border: 1.5px solid #4a5568 !important;
        color: #ffffff !important;
      }
      .stSelectbox [data-baseweb="select"] span,
      .stSelectbox [data-baseweb="select"] div,
      div[data-baseweb="select"] * {
        color: #ffffff !important;
      }
      div[data-baseweb="select"] svg {
        fill: #ffffff !important;
        color: #ffffff !important;
      }

      /* ── Options déroulantes : fond blanc, texte noir, hover bleu clair ── */
      div[data-baseweb="popover"],
      div[data-baseweb="popover"] > div,
      div[data-baseweb="menu"],
      ul[role="listbox"] {
        background-color: #ffffff !important;
        background: #ffffff !important;
        border: 1px solid var(--gris-bordure) !important;
        border-radius: 8px !important;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1) !important;
        padding: 4px !important;
      }
      ul[role="listbox"] li,
      li[role="option"],
      div[role="option"],
      [data-baseweb="menu"] li {
        background-color: #ffffff !important;
        background: #ffffff !important;
        color: var(--gris-texte) !important;
        font-size: 14px !important;
        padding: 9px 12px !important;
        border-radius: 4px !important;
        margin: 2px 0 !important;
        cursor: pointer !important;
      }
      ul[role="listbox"] li *,
      li[role="option"] *,
      div[role="option"] * {
        color: var(--gris-texte) !important;
      }
      ul[role="listbox"] li:hover,
      li[role="option"]:hover,
      div[role="option"]:hover {
        background-color: var(--amen-clair) !important;
        background: var(--amen-clair) !important;
      }
      ul[role="listbox"] li[aria-selected="true"],
      li[role="option"][aria-selected="true"],
      div[role="option"][aria-selected="true"] {
        background-color: var(--amen-principal) !important;
        background: var(--amen-principal) !important;
        color: #ffffff !important;
        font-weight: 600 !important;
      }
      ul[role="listbox"] li[aria-selected="true"] *,
      li[role="option"][aria-selected="true"] * {
        color: #ffffff !important;
      }

      /* ── Bouton "Se connecter" — bleu marine #003366 ── */
      .stButton > button {
        padding: 14px 1rem !important;
        width: 100% !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        gap: 0.5rem !important;
        border-radius: 6px !important;
        background-color: var(--amen-principal) !important;
        color: #ffffff !important;
        border: none !important;
        cursor: pointer !important;
        transition: all 0.2s ease !important;
        font-weight: 700 !important;
        font-size: 14px !important;
        box-shadow: 0 2px 8px rgba(0, 51, 102, 0.25) !important;
        margin-top: 10px !important;
      }

      .stButton > button:hover {
        background-color: var(--amen-secondaire) !important;
        color: #ffffff !important;
        transform: translateY(-1px);
      }

      .stButton > button:active {
        transform: scale(0.98);
      }

      .forgot-link {
        text-align: right;
        font-size: 12px;
        color: #7F8C8D;
        cursor: pointer;
        margin-top: -6px;
        margin-bottom: 12px;
      }
      .forgot-link a, .forgot-link:hover {
        color: var(--amen-secondaire);
        text-decoration: underline;
      }

      .auth-footer {
        text-align: center;
        font-size: 11px;
        color: #95A5A6;
        margin-top: 24px;
      }
    </style>
    """.replace("{SIEGE_B64}", SIEGE_B64)


    st.markdown(css_content, unsafe_allow_html=True)
    st.markdown("<div style='height:6vh'></div>", unsafe_allow_html=True)
    _, col, _ = st.columns([1, 1.35, 1])

    with col:
        st.markdown(f"""
        <div class="form-container">
          <div class="auth-logo">
            <img src="data:image/jpeg;base64,{LOGO_B64}" />
          </div>
          <div class="title">Scoring de Crédit</div>
          <div class="sub-title">Espace réservé aux collaborateurs Amen Bank</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

        mode = st.radio(
            "",
            options=["Connexion", "Créer un compte"],
            horizontal=True,
            label_visibility="collapsed"
        )

        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

        # ── Formulaire de connexion (Email et Mot de passe uniquement)
        if mode == "Connexion":
            with st.form("form_login", clear_on_submit=False):
                email = st.text_input(
                    "Adresse email ",
                    placeholder="prenom.nom@amenbank.com.tn"
                )
                password = st.text_input(
                    "Mot de passe",
                    type="password",
                    placeholder="••••••••"
                )
                st.markdown(
                    "<div class='forgot-link'>Mot de passe oublié ?</div>",
                    unsafe_allow_html=True
                )
                submit = st.form_submit_button(
                    "Se connecter",
                    use_container_width=True
                )

            components.html("""
            <script>
              const fix = () => {
                const doc = window.parent.document;
                doc.querySelectorAll('input[type="password"]').forEach(el => {
                  el.setAttribute('autocomplete', 'current-password');
                  el.setAttribute('data-lpignore', 'true');
                  el.setAttribute('data-1p-ignore', 'true');
                  el.setAttribute('data-bwignore', 'true');
                  el.setAttribute('data-form-type', 'login');
                });
                doc.querySelectorAll('input[type="email"], input[type="text"]').forEach(el => {
                  el.setAttribute('autocomplete', 'username');
                });
              };
              fix();
              const obs = new MutationObserver(fix);
              obs.observe(window.parent.document.body, {childList: true, subtree: true});
              setTimeout(() => obs.disconnect(), 5000);
            </script>
            """, height=0)

            if submit:
                if not email:
                    st.error("Veuillez saisir votre adresse email.")
                elif not email_valide(email):
                    st.error("Seuls les comptes @amenbank.com.tn sont autorisés.")
                elif not password:
                    st.error("Veuillez saisir votre mot de passe.")
                else:
                    user = verifier_identifiants(email, password)
                    if user:
                        st.session_state.update({
                            "connecte": True,
                            "email"   : email.strip().lower(),
                            "nom"     : user["nom"],
                            "prenom"  : user["prenom"],
                            "role"    : user["role"],
                            "heure"   : datetime.now().strftime("%H:%M")
                        })
                        st.rerun()
                    else:
                        st.error("Email ou mot de passe incorrect.")

        # ── Formulaire Créer un compte
        else:
            with st.form("form_register", clear_on_submit=False):
                email_r = st.text_input(
                    "Adresse email professionnelle",
                    placeholder="prenom.nom@amenbank.com.tn"
                )
                col1, col2 = st.columns(2)
                with col1:
                    prenom_r = st.text_input("Prénom", placeholder="Aycha")
                with col2:
                    nom_r = st.text_input("Nom", placeholder="Boulila")
                role_r = st.selectbox(
                    "Rôle professionnel",
                    ["Chargé(e) d'Études", "Analyste Crédit",
                     "Responsable Risques", "Directeur d'Agence",
                     "Autre"]
                )
                pw1 = st.text_input(
                    "Mot de passe",
                    type="password",
                    placeholder="Minimum 8 caractères"
                )
                pw2 = st.text_input(
                    "Confirmer le mot de passe",
                    type="password",
                    placeholder="••••••••"
                )
                submit_r = st.form_submit_button(
                    "Créer mon compte",
                    use_container_width=True
                )

            components.html("""
            <script>
              const fix = () => {
                const doc = window.parent.document;
                doc.querySelectorAll('input[type="password"]').forEach(el => {
                  el.setAttribute('autocomplete', 'new-password');
                  el.setAttribute('data-lpignore', 'true');
                  el.setAttribute('data-1p-ignore', 'true');
                  el.setAttribute('data-bwignore', 'true');
                  el.setAttribute('data-form-type', 'signup');
                });
                doc.querySelectorAll('input[type="email"], input[type="text"]').forEach(el => {
                  el.setAttribute('autocomplete', 'off');
                });
              };
              fix();
              const obs = new MutationObserver(fix);
              obs.observe(window.parent.document.body, {childList: true, subtree: true});
              setTimeout(() => obs.disconnect(), 5000);
            </script>
            """, height=0)

            if submit_r:
                ok = True
                if not email_r:
                    st.error("Veuillez saisir votre adresse email.")
                    ok = False
                elif not email_valide(email_r):
                    st.error("Seuls les comptes @amenbank.com.tn sont autorisés.")
                    ok = False
                elif not prenom_r or not nom_r:
                    st.error("Veuillez renseigner votre prénom et votre nom.")
                    ok = False
                elif len(pw1) < 8:
                    st.error("Le mot de passe doit contenir au moins 8 caractères.")
                    ok = False
                elif pw1 != pw2:
                    st.error("Les mots de passe ne correspondent pas.")
                    ok = False

                if ok:
                    success, msg = creer_compte(
                        email_r, nom_r, prenom_r, role_r, pw1
                    )
                    if success:
                        st.success("Compte créé avec succès ! Vous pouvez maintenant basculer sur 'Connexion'.")
                    else:
                        st.error(msg)

        st.markdown("""
        <div class="auth-footer">
          © 2025 Amen Bank — Accès sécurisé réservé aux collaborateurs autorisés
        </div>
        """, unsafe_allow_html=True)