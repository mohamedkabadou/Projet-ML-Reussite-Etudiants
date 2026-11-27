
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Prédiction de la réussite scolaire",
    page_icon="🎓",
    layout="wide"
)

modele = joblib.load("model.joblib")

st.title("🎓 Prédiction de la réussite scolaire")

st.write(
    "Application de détection précoce des étudiants "
    "présentant un risque d'échec scolaire."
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

            predictions = modele.predict(donnees[colonnes])

            resultats = donnees.copy()

            resultats["Prediction"] = [
                "Réussite" if p == 1 else "Risque d'échec"
                for p in predictions
            ]

            st.dataframe(resultats)

    else:
        st.error("Colonnes manquantes dans le fichier CSV.")
