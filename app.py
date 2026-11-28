
import streamlit as st
import pandas as pd
import joblib

# Configuration
st.set_page_config(
    page_title="Prédiction de la réussite scolaire",
    page_icon="🎓",
    layout="wide"
)

# Chargement du modèle
modele = joblib.load("model.joblib")

# Seuil optimisé sur les données d'entraînement
SEUIL = 0.616

st.title("🎓 Prédiction de la réussite scolaire")

st.write(
    "Application de détection précoce des élèves "
    "présentant un risque d'échec scolaire."
)

st.info(
    "Ce modèle utilise les informations disponibles en début d'année "
    "et n'utilise pas les notes G1 et G2."
)

fichier = st.file_uploader(
    "Importer un fichier CSV",
    type=["csv"]
)

if fichier is not None:

    donnees = pd.read_csv(fichier)

    colonnes = list(modele.feature_names_in_)

    if set(colonnes).issubset(donnees.columns):

        if st.button("Prédire les résultats"):

            # Garder uniquement les variables utilisées par le modèle
            X = donnees[colonnes]

            # Probabilité de la classe Échec (classe 0)
            probabilites = modele.predict_proba(X)[:, 0]

            # Application du seuil optimisé
            predictions = [
                "Risque d'échec" if p >= SEUIL else "Réussite"
                for p in probabilites
            ]

            resultats = donnees.copy()

            resultats["Prediction"] = predictions
            resultats["Probabilité de risque (%)"] = (
                probabilites * 100
            ).round(2)

            st.subheader("Résultats des prédictions")
            st.dataframe(resultats, use_container_width=True)

            st.write(
                "Seuil de décision utilisé :",
                SEUIL
            )

    else:
        manquantes = [
            col for col in colonnes
            if col not in donnees.columns
        ]

        st.error(
            "Colonnes manquantes dans le fichier CSV : "
            + ", ".join(manquantes)
        )
