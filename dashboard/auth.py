import streamlit as st
import hashlib
from datetime import datetime

# ─── Base de données des utilisateurs autorisés ───────────
# Format : "email" : {"nom", "prenom", "role", "password_hash"}
# Le mot de passe est hashé en SHA256 pour la sécurité
#
# Pour générer un hash : hashlib.sha256("motdepasse".encode()).hexdigest()
# Mot de passe par défaut : "AmenBank2024"

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

UTILISATEURS = {
    "aycha.boulila@amenbank.com.tn": {
        "nom"          : "Boulila",
        "prenom"       : "Aycha",
        "role"         : "Chargée d'Études",
        "password_hash": hash_password("AmenBank2024")
    },
    "admin@amenbank.com.tn": {
        "nom"          : "Admin",
        "prenom"       : "Système",
        "role"         : "Administrateur",
        "password_hash": hash_password("Admin2024")
    },
    # Ajoute d'autres utilisateurs ici si besoin
}

DOMAINE_AUTORISE = "amenbank.com.tn"

# ─── Vérification de l'email ──────────────────────────────
def email_valide(email: str) -> bool:
    """
    Vérifie que l'email appartient au domaine Amen Bank
    Ex: aycha.boulila@amenbank.com.tn → valide
        gmail@gmail.com               → invalide
    """
    return email.strip().lower().endswith(f"@{DOMAINE_AUTORISE}")

# ─── Vérification des identifiants ────────────────────────
def verifier_identifiants(email: str, password: str) -> dict | None:
    """
    Retourne les infos de l'utilisateur si identifiants corrects
    Retourne None si email ou mot de passe incorrect
    """
    email = email.strip().lower()

    # Vérifier que l'email est dans la liste
    if email not in UTILISATEURS:
        return None

    # Vérifier le mot de passe
    user = UTILISATEURS[email]
    if user["password_hash"] == hash_password(password):
        return user

    return None

# ─── Page de connexion ────────────────────────────────────
def afficher_page_connexion():
    """
    Affiche la page de connexion avec le design Amen Bank
    """
    # CSS de la page de connexion
    st.markdown("""
    <style>
        .login-container {
            max-width: 450px;
            margin: 0 auto;
            padding: 40px;
            background: white;
            border-radius: 16px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.12);
            text-align: center;
        }
        .login-titre {
            color: #00A651;
            font-size: 26px;
            font-weight: bold;
            margin: 15px 0 5px 0;
        }
        .login-sous-titre {
            color: #666;
            font-size: 14px;
            margin-bottom: 25px;
        }
        .login-domaine {
            background: #f0f9f4;
            border: 1px solid #00A651;
            border-radius: 8px;
            padding: 10px;
            color: #00A651;
            font-size: 13px;
            margin-bottom: 20px;
        }
    </style>
    """, unsafe_allow_html=True)

    # Centrer avec des colonnes
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        # Logo
        import os
        from PIL import Image
        logo_path = os.path.join(
            os.path.dirname(__file__), "assets", "logo.jpg"
        )
        if os.path.exists(logo_path):
            logo = Image.open(logo_path)
            st.image(logo, width=200)

        st.markdown("""
        <div style="text-align:center;">
            <h2 style="color:#00A651; font-size:24px; margin:10px 0 5px 0;">
                🏦 Scoring de Crédit
            </h2>
            <p style="color:#0070B8; font-size:14px; margin:0 0 20px 0;">
                Amen Bank — Accès Sécurisé
            </p>
            <div class="login-domaine">
                🔒 Réservé aux employés <b>@amenbank.com.tn</b>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Formulaire de connexion
        with st.form("form_connexion"):
            email = st.text_input(
                "📧 Email professionnel",
                placeholder="prenom.nom@amenbank.com.tn"
            )
            password = st.text_input(
                "🔑 Mot de passe",
                type="password",
                placeholder="Votre mot de passe"
            )

            col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
            with col_btn2:
                connexion = st.form_submit_button(
                    "🔐 Se connecter",
                    use_container_width=True
                )

        # Traitement de la connexion
        if connexion:
            if not email:
                st.error("❌ Veuillez saisir votre email.")

            elif not email_valide(email):
                st.error(
                    f"❌ Email invalide.\n\n"
                    f"Seuls les emails **@{DOMAINE_AUTORISE}** sont autorisés."
                )

            else:
                user = verifier_identifiants(email, password)
                if user:
                    # Connexion réussie → sauvegarder dans session
                    st.session_state["connecte"]    = True
                    st.session_state["email"]       = email
                    st.session_state["nom"]         = user["nom"]
                    st.session_state["prenom"]      = user["prenom"]
                    st.session_state["role"]        = user["role"]
                    st.session_state["heure_connexion"] = datetime.now().strftime("%H:%M")
                    st.success(f"✅ Bienvenue {user['prenom']} {user['nom']} !")
                    st.rerun()
                else:
                    st.error("❌ Email ou mot de passe incorrect.")

        # Info mot de passe par défaut
        st.markdown("""
        <div style="text-align:center; margin-top:20px;
                    padding:10px; background:#fff3cd;
                    border-radius:8px; font-size:12px; color:#856404;">
            💡 Mot de passe par défaut : <b>AmenBank2024</b>
        </div>
        """, unsafe_allow_html=True)

# ─── Vérification de la session ───────────────────────────
def est_connecte() -> bool:
    return st.session_state.get("connecte", False)

# ─── Déconnexion ──────────────────────────────────────────
def deconnecter():
    for key in ["connecte", "email", "nom", "prenom",
                "role", "heure_connexion"]:
        if key in st.session_state:
            del st.session_state[key]
    st.rerun()