
VERT_AMEN = "#00A651"
BLEU_AMEN = "#0070B8"

def get_css():
    return f"""
    <style>
        /* ── Fond général ── */
        .stApp {{
            background-color: #F0F4F8;
        }}

        /* ── Cartes métriques ── */
        .carte {{
            background: white;
            border-radius: 12px;
            padding: 18px;
            text-align: center;
            box-shadow: 0 2px 10px rgba(0,0,0,0.08);
            border-top: 4px solid {VERT_AMEN};
            margin-bottom: 15px;
        }}
        .carte h3 {{
            color: #777;
            font-size: 12px;
            margin: 0 0 6px 0;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        .carte h2 {{
            color: {VERT_AMEN};
            font-size: 26px;
            font-weight: bold;
            margin: 0;
        }}

        /* ── Titres de sections ── */
        .section-titre {{
            color: {VERT_AMEN};
            font-size: 17px;
            font-weight: bold;
            border-bottom: 2px solid {VERT_AMEN};
            padding-bottom: 6px;
            margin: 20px 0 15px 0;
        }}

        /* ── Résultats de prédiction ── */
        .res-faible {{
            background: linear-gradient(135deg, #d4edda, #c3e6cb);
            border: 2px solid #28a745;
            border-radius: 12px;
            padding: 20px;
            text-align: center;
        }}
        .res-moyen {{
            background: linear-gradient(135deg, #fff3cd, #ffeaa7);
            border: 2px solid #ffc107;
            border-radius: 12px;
            padding: 20px;
            text-align: center;
        }}
        .res-eleve {{
            background: linear-gradient(135deg, #f8d7da, #f5c6cb);
            border: 2px solid #dc3545;
            border-radius: 12px;
            padding: 20px;
            text-align: center;
        }}
        .res-tres-eleve {{
            background: linear-gradient(135deg, #d6001c, #a00015);
            border: 2px solid #8B0000;
            border-radius: 12px;
            padding: 20px;
            text-align: center;
            color: white;
        }}

        /* ── Bouton principal ── */
        .stButton > button {{
            background: linear-gradient(135deg, {VERT_AMEN}, {BLEU_AMEN});
            color: white;
            border: none;
            border-radius: 8px;
            padding: 12px 30px;
            font-size: 16px;
            font-weight: bold;
            width: 100%;
            box-shadow: 0 4px 12px rgba(0,166,81,0.3);
            transition: all 0.3s;
        }}
        .stButton > button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0,166,81,0.4);
        }}

        /* ── Info client sidebar ── */
        .user-card {{
            background: linear-gradient(135deg, {VERT_AMEN}, {BLEU_AMEN});
            color: white;
            border-radius: 10px;
            padding: 15px;
            text-align: center;
            margin-bottom: 15px;
        }}

        /* ── Footer ── */
        .footer {{
            background: linear-gradient(135deg, {VERT_AMEN}, {BLEU_AMEN});
            color: white;
            text-align: center;
            padding: 15px;
            border-radius: 10px;
            margin-top: 30px;
            font-size: 13px;
        }}
    </style>
    """