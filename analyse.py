# ============================================================
# Analyse du dataset : Jeu de cartes tunisien Chkoba
# IHEC Carthage - Data Science - 1ere annee
# ============================================================

import pandas as pd

# ============================================================
# 1. CHARGER LES DONNEES
# ============================================================

df = pd.read_csv("chkoba_clean.csv")

# ============================================================
# 2. COMPRENDRE LE DATASET
# ============================================================

print("==== Les premieres lignes ====")
print(df.head())

print("\n==== Les dernieres lignes ====")
print(df.tail())

print("\n==== Dimensions (lignes, colonnes) ====")
print(df.shape)

print("\n==== Types des colonnes ====")
print(df.dtypes)

print("\n==== Informations generales ====")
print(df.info())

print("\n==== Statistiques descriptives ====")
print(df.describe())

# ============================================================
# 3. VALEURS MANQUANTES
# ============================================================

print("\n==== Valeurs manquantes par colonne ====")
print(df.isnull().sum())

# ============================================================
# 4. DOUBLONS
# ============================================================

print("\n==== Nombre de doublons ====")
print(df.duplicated().sum())

# ============================================================
# 5. COMPTER LES VALEURS
# ============================================================

print("\n==== Nombre de joueurs par ville ====")
print(df["Ville"].value_counts())

print("\n==== Repartition par type de joueur ====")
print(df["Type_Joueur"].value_counts())

print("\n==== Repartition par sexe ====")
print(df["Sexe"].value_counts())

print("\n==== Carte favorite la plus choisie ====")
print(df["Carte_Favorite"].value_counts())

print("\n==== Joueurs avec conflits ====")
print(df["Conflit"].value_counts())

print("\n==== Joueurs qui rage quit ====")
print(df["Rage_Quit"].value_counts())

print("\n==== Joueurs dont le sommeil est affecte ====")
print(df["Sommeil_Affecte"].value_counts())

# ============================================================
# 6. FILTRAGE
# ============================================================

print("\n==== Joueurs qui jouent plus de 10 parties par semaine ====")
print(df[df["Parties_Semaine"] > 10])

print("\n==== Joueurs a Tunis qui ont des conflits ====")
print(df[(df["Ville"] == "Tunis") & (df["Conflit"] == "Yes")])

print("\n==== Joueurs a Tunis OU a Sfax ====")
print(df[(df["Ville"] == "Tunis") | (df["Ville"] == "Sfax")])

print("\n==== Filtrer plusieurs villes ====")
print(df[df["Ville"].isin(["Tunis", "Sfax", "Sousse"])])

print("\n==== Joueurs qui rage quit ET dont le sommeil est affecte ====")
print(df[(df["Rage_Quit"] == "Yes") & (df["Sommeil_Affecte"] == "Yes")])

# ============================================================
# 7. TRI
# ============================================================

print("\n==== Tri par heures de jeu (croissant) ====")
print(df.sort_values(by="Heures_Moy").head(10))

print("\n==== Tri par niveau de stress (decroissant) ====")
print(df.sort_values(by="Niveau_Stress", ascending=False).head(10))

print("\n==== Tri par ville puis par parties par semaine ====")
print(df.sort_values(by=["Ville", "Parties_Semaine"]).head(10))

# ============================================================
# 8. GROUPBY - ANALYSE PAR GROUPE
# ============================================================

print("\n==== Heures de jeu moyennes par ville ====")
print(df.groupby("Ville")["Heures_Moy"].mean().round(2))

print("\n==== Stress moyen par type de joueur ====")
print(df.groupby("Type_Joueur")["Niveau_Stress"].mean().round(2))

print("\n==== Parties par semaine : moyenne, max, min par ville ====")
print(df.groupby("Ville")["Parties_Semaine"].agg(["mean", "max", "min"]).round(2))

print("\n==== Stress moyen par sexe ====")
print(df.groupby("Sexe")["Niveau_Stress"].mean().round(2))

# ============================================================
# 9. QUESTIONS INTERESSANTES
# ============================================================

print("\n" + "="*50)
print("ANALYSE DES QUESTIONS INTERESSANTES")
print("="*50)

print("\nQ1 - Taux de conflit par ville :")
print(df.groupby("Ville")["Conflit"].apply(lambda x: (x == "Yes").mean()).round(3))

print("\nQ2 - Qui rage quit le plus : homme ou femme ?")
print(df.groupby("Sexe")["Rage_Quit"].apply(lambda x: (x == "Yes").mean()).round(3))

print("\nQ3 - Heures de jeu selon impact sur le sommeil :")
print(df.groupby("Sommeil_Affecte")["Heures_Moy"].mean().round(2))

print("\nQ4 - Ville avec le plus de parties par semaine :")
print(df.groupby("Ville")["Parties_Semaine"].mean().sort_values(ascending=False).round(2))

print("\nQ5 - Taux de conflit 7 Dinari par carte favorite :")
print(df.groupby("Carte_Favorite")["Conflit_7_Dinari"].apply(lambda x: (x == "Yes").mean()).round(3))

print("\n✅ Analyse terminee !")
