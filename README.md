# 🎓 Prédiction de la réussite scolaire

## 📌 Présentation du projet

Ce projet de Machine Learning vise à identifier précocement les élèves présentant un risque d'échec scolaire afin de permettre aux établissements d'intervenir à temps et de proposer un accompagnement pédagogique adapté.

Le projet utilise le jeu de données **Student Performance** provenant de l'UCI Machine Learning Repository.

## 🎯 Objectifs

- Analyser les facteurs associés à la réussite scolaire.
- Construire des modèles de classification.
- Comparer les performances avec et sans les notes G1 et G2.
- Détecter les élèves à risque dès le début de l'année scolaire.
- Développer une application web permettant de réaliser des prédictions à partir d'un fichier CSV.

## 📂 Jeu de données

- Source : UCI Machine Learning Repository
- Dataset : Student Performance
- Matière utilisée : Mathématiques
- Nombre d'élèves : 395
- Nombre de variables initiales : 33

La variable cible est construite à partir de G3 :

- `0` : Échec (G3 < 10)
- `1` : Réussite (G3 >= 10)

## ⚙️ Méthodologie

1. Exploration et visualisation des données (EDA).
2. Préparation des données et création de la variable cible.
3. Prétraitement avec `SimpleImputer`, `StandardScaler`, `OneHotEncoder` et `ColumnTransformer`.
4. Division des données en ensembles d'entraînement et de test.
5. Comparaison de plusieurs algorithmes.
6. Validation croisée stratifiée à 5 plis.
7. Optimisation du modèle et du seuil de décision.
8. Déploiement d'une application avec Streamlit.

## 🤖 Modèles testés

- Dummy Classifier
- Logistic Regression
- Decision Tree
- Random Forest

## 📊 Résultats principaux

Le modèle retenu pour la prédiction précoce est une régression logistique avec pondération des classes (`class_weight='balanced'`), sans les variables G1 et G2.

Seuil de décision retenu : `0.616`.

| Métrique | Résultat sur le test |
|---|---:|
| Accuracy | 0.708 |
| Recall – Échec | 0.450 |
| Precision – Échec | 0.250 |
| F1-score – Échec | 0.321 |

Le modèle a détecté 9 élèves en situation d'échec parmi les 20 élèves concernés dans le jeu de test.

## 🌐 Application web

L'application permet d'importer un fichier CSV et d'obtenir une prédiction pour chaque élève.

Application déployée : [https://reussite-etudiants.streamlit.app/](https://reussite-etudiants.streamlit.app/)

## 🛠️ Technologies utilisées

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

## ⚠️ Limites du projet

- Le jeu de données concerne des élèves portugais et n'est pas nécessairement représentatif de tous les systèmes éducatifs.
- Les classes sont déséquilibrées.
- Les variables sensibles, comme le sexe et la situation familiale, peuvent introduire des biais.
- Le rappel de la classe Échec reste limité.
- Les notes G1 et G2 ne sont pas disponibles pour une prédiction en début d'année.

Les prédictions constituent une aide à l'identification des élèves nécessitant un accompagnement. Elles ne doivent pas remplacer l'évaluation pédagogique humaine ni conduire à des décisions discriminatoires.

## 🔮 Améliorations futures

- Tester le modèle sur d'autres établissements.
- Étudier et réduire les biais.
- Améliorer la détection des élèves à risque.
- Tester d'autres algorithmes.
- Ajouter des fonctionnalités de suivi pédagogique.

## 👨‍💻 Auteurs

**Mohamed Kabadou**
**Nour Krid**

Projet académique de Machine Learning.
