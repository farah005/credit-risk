from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import joblib
import numpy as np
import pandas as pd
import shap
import uvicorn
import csv
import os
from datetime import datetime

# ─── Chargement du modèle ─────────────────────────────────
print("🔄 Chargement du modèle XGBoost...")
try:
    xgb_model     = joblib.load("xgb_model.pkl")
    scaler        = joblib.load("scaler.pkl")
    feature_names = joblib.load("feature_names.pkl")
    explainer     = joblib.load("shap_explainer.pkl")
    print("✅ Modèle chargé avec succès !")
except Exception as e:
    print(f"❌ Erreur : {e}")
    raise

# ─── Création de l'app ────────────────────────────────────
app = FastAPI(
    title="API Scoring de Crédit — Amen Bank",
    description="Prédiction du risque de défaut de crédit",
    version="2.0.0"
)

# CORS → permet au dashboard Streamlit de communiquer avec l'API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Modèle de données client ─────────────────────────────
class ClientData(BaseModel):
    person_age                 : float = Field(..., ge=18,  le=100)
    person_income              : float = Field(..., ge=0)
    person_emp_length          : float = Field(..., ge=0,   le=60)
    loan_amnt                  : float = Field(..., ge=0)
    loan_int_rate              : float = Field(..., ge=0,   le=30)
    loan_percent_income        : float = Field(..., ge=0,   le=1)
    cb_person_cred_hist_length : float = Field(..., ge=0)
    person_home_ownership      : str
    loan_intent                : str
    loan_grade                 : str
    cb_person_default_on_file  : str

    class Config:
        json_schema_extra = {
            "example": {
                "person_age"               : 30,
                "person_income"            : 45000,
                "person_emp_length"        : 5,
                "loan_amnt"                : 10000,
                "loan_int_rate"            : 12.5,
                "loan_percent_income"      : 0.22,
                "cb_person_cred_hist_length": 4,
                "person_home_ownership"    : "RENT",
                "loan_intent"             : "PERSONAL",
                "loan_grade"              : "B",
                "cb_person_default_on_file": "N"
            }
        }

# ─── Préparation des données ──────────────────────────────
def preparer_donnees(client: ClientData) -> pd.DataFrame:
    data = {
        "person_age"               : client.person_age,
        "person_income"            : client.person_income,
        "person_emp_length"        : client.person_emp_length,
        "loan_amnt"                : client.loan_amnt,
        "loan_int_rate"            : client.loan_int_rate,
        "loan_percent_income"      : client.loan_percent_income,
        "cb_person_cred_hist_length": client.cb_person_cred_hist_length,
        "debt_to_income"           : client.loan_amnt / client.person_income
    }

    for cat in ["MORTGAGE", "OTHER", "OWN", "RENT"]:
        data[f"person_home_ownership_{cat}"] = 1 if client.person_home_ownership == cat else 0

    for cat in ["DEBTCONSOLIDATION", "EDUCATION", "HOMEIMPROVEMENT",
                "MEDICAL", "PERSONAL", "VENTURE"]:
        data[f"loan_intent_{cat}"] = 1 if client.loan_intent == cat else 0

    for cat in ["A", "B", "C", "D", "E", "F", "G"]:
        data[f"loan_grade_{cat}"] = 1 if client.loan_grade == cat else 0

    for cat in ["N", "Y"]:
        data[f"cb_person_default_on_file_{cat}"] = 1 if client.cb_person_default_on_file == cat else 0

    df_client = pd.DataFrame([data])
    df_client = df_client.reindex(columns=feature_names, fill_value=0)
    return df_client

# ─── Sauvegarde dans historique CSV ───────────────────────
def sauvegarder_historique(client: ClientData, resultat: dict):
    fichier = "historique_predictions.csv"
    existe  = os.path.exists(fichier)

    with open(fichier, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not existe:
            writer.writerow([
                "date", "heure", "age", "revenu", "montant_pret",
                "taux_interet", "grade", "probabilite_defaut",
                "decision", "niveau_risque"
            ])
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d"),
            datetime.now().strftime("%H:%M:%S"),
            client.person_age,
            client.person_income,
            client.loan_amnt,
            client.loan_int_rate,
            client.loan_grade,
            resultat["probabilite_defaut"],
            resultat["decision"],
            resultat["niveau_risque"]
        ])

# ─── ENDPOINT 1 : Accueil ─────────────────────────────────
@app.get("/")
def accueil():
    return {
        "message"    : "✅ API Amen Bank — Scoring de Crédit",
        "version"    : "2.0.0",
        "endpoints"  : {
            "prediction"   : "POST /predict",
            "historique"   : "GET  /historique",
            "statistiques" : "GET  /statistiques",
            "documentation": "GET  /docs"
        }
    }

# ─── ENDPOINT 2 : Health ──────────────────────────────────
@app.get("/health")
def health():
    return {
        "status"      : "✅ opérationnel",
        "modele"      : "XGBoost",
        "nb_features" : len(feature_names)
    }

# ─── ENDPOINT 3 : Prédiction ──────────────────────────────
@app.post("/predict")
def predire(client: ClientData):
    try:
        # Préparer les données
        df_client = preparer_donnees(client)

        # Prédiction
        probas          = xgb_model.predict_proba(df_client)[0]
        prob_bon_payeur = float(probas[0])
        prob_defaut     = float(probas[1])

        # Décision
        if prob_defaut < 0.25:
            niveau_risque = "FAIBLE"
            decision      = "✅ RISQUE FAIBLE — Prêt recommandé"
            couleur       = "green"
        elif prob_defaut < 0.50:
            niveau_risque = "MOYEN"
            decision      = "⚠️ RISQUE MOYEN — Analyse approfondie recommandée"
            couleur       = "orange"
        elif prob_defaut < 0.75:
            niveau_risque = "ÉLEVÉ"
            decision      = "❌ RISQUE ÉLEVÉ — Prêt déconseillé"
            couleur       = "red"
        else:
            niveau_risque = "TRÈS ÉLEVÉ"
            decision      = "🚫 RISQUE TRÈS ÉLEVÉ — Prêt refusé"
            couleur       = "darkred"

        # Comparaison avec les clients similaires
        pct_plus_risque = round(prob_defaut * 100, 1)
        comparaison = f"Ce client est plus risqué que {pct_plus_risque}% des clients moyens"

        # SHAP
        shap_vals = explainer.shap_values(df_client)
        shap_dict = dict(zip(feature_names, shap_vals[0]))
        top5_shap = sorted(
            shap_dict.items(),
            key=lambda x: abs(x[1]),
            reverse=True
        )[:5]

        explication = [
            {
                "variable"    : var,
                "valeur_shap" : round(float(val), 4),
                "impact"      : "🔴 augmente le risque" if val > 0 else "🟢 diminue le risque"
            }
            for var, val in top5_shap
        ]

        resultat = {
            "probabilite_defaut"    : round(prob_defaut, 4),
            "probabilite_bon_payeur": round(prob_bon_payeur, 4),
            "decision"              : decision,
            "niveau_risque"         : niveau_risque,
            "couleur"               : couleur,
            "comparaison"           : comparaison,
            "explication_shap"      : explication
        }

        # Sauvegarder dans l'historique
        sauvegarder_historique(client, resultat)

        return resultat

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ─── ENDPOINT 4 : Historique ──────────────────────────────
@app.get("/historique")
def historique():
    """
    Retourne les 50 dernières prédictions
    sauvegardées dans le fichier CSV
    """
    fichier = "historique_predictions.csv"
    if not os.path.exists(fichier):
        return {"message": "Aucune prédiction encore effectuée", "data": []}

    df_hist = pd.read_csv(fichier)
    return {
        "total_predictions" : len(df_hist),
        "data"              : df_hist.tail(50).to_dict(orient="records")
    }

# ─── ENDPOINT 5 : Statistiques ────────────────────────────
@app.get("/statistiques")
def statistiques():
    """
    Retourne des statistiques sur toutes les prédictions
    effectuées depuis le lancement de l'API
    """
    fichier = "historique_predictions.csv"
    if not os.path.exists(fichier):
        return {"message": "Aucune donnée disponible"}

    df_hist = pd.read_csv(fichier)
    total   = len(df_hist)

    return {
        "total_analyses"        : total,
        "risque_faible"         : int((df_hist["niveau_risque"] == "FAIBLE").sum()),
        "risque_moyen"          : int((df_hist["niveau_risque"] == "MOYEN").sum()),
        "risque_eleve"          : int((df_hist["niveau_risque"] == "ÉLEVÉ").sum()),
        "risque_tres_eleve"     : int((df_hist["niveau_risque"] == "TRÈS ÉLEVÉ").sum()),
        "probabilite_moyenne"   : round(float(df_hist["probabilite_defaut"].mean()), 4),
        "taux_refus"            : round(
            float((df_hist["probabilite_defaut"] >= 0.50).mean()) * 100, 1
        )
    }

# ─── Lancement ────────────────────────────────────────────
if __name__ == "__main__":
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)