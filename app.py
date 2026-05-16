# ============================================================
# Application Streamlit : Jeu de cartes tunisien Chkoba
# IHEC Carthage - Data Science - 1ere annee
# ============================================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ── Configuration de la page ──────────────────────────────────
st.set_page_config(page_title="Chkoba Analytics", page_icon="🃏", layout="wide")

st.title("🃏 Analyse du jeu tunisien Chkoba")
st.markdown("---")

# ── Chargement des donnees ────────────────────────────────────
df = pd.read_csv("chkoba_clean.csv")

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SIDEBAR — Filtres
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.sidebar.title("⚙️ Filtres")

villes      = st.sidebar.multiselect("Ville",
                sorted(df["Ville"].unique()),
                default=sorted(df["Ville"].unique()))

sexes       = st.sidebar.multiselect("Sexe",
                df["Sexe"].unique(),
                default=list(df["Sexe"].unique()))

types       = st.sidebar.multiselect("Type de joueur",
                df["Type_Joueur"].unique(),
                default=list(df["Type_Joueur"].unique()))

age_min, age_max = st.sidebar.slider("Age",
                int(df["Age"].min()), int(df["Age"].max()),
                (int(df["Age"].min()), int(df["Age"].max())))

# Appliquer les filtres
dff = df[
    df["Ville"].isin(villes) &
    df["Sexe"].isin(sexes) &
    df["Type_Joueur"].isin(types) &
    df["Age"].between(age_min, age_max)
]

st.sidebar.markdown(f"**{len(dff)} joueurs** selectionnes")

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ONGLETS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📋 Dataset",
    "📊 Statistiques",
    "📈 Graphiques",
    "🧠 Analyse",
    "🎮 Quel joueur es-tu ?"
])

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 1 — Dataset
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tab1:
    st.subheader("📋 Le dataset")
    st.write(f"Nombre de lignes : **{len(dff)}**  |  Nombre de colonnes : **{len(dff.columns)}**")
    st.dataframe(dff, use_container_width=True)

    st.markdown("---")
    st.download_button(
        label="⬇️ Telecharger le CSV",
        data=dff.to_csv(index=False).encode("utf-8"),
        file_name="chkoba_filtre.csv",
        mime="text/csv"
    )

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 2 — Statistiques
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tab2:
    st.subheader("📊 Statistiques descriptives")
    st.dataframe(dff.describe().round(2), use_container_width=True)

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Joueurs par ville")
        st.dataframe(dff["Ville"].value_counts().reset_index().rename(
            columns={"index":"Ville","Ville":"Nb joueurs"}), use_container_width=True)

        st.subheader("Repartition par sexe")
        st.dataframe(dff["Sexe"].value_counts().reset_index().rename(
            columns={"index":"Sexe","Sexe":"Nb joueurs"}), use_container_width=True)

    with col2:
        st.subheader("Type de joueur")
        st.dataframe(dff["Type_Joueur"].value_counts().reset_index().rename(
            columns={"index":"Type","Type_Joueur":"Nb joueurs"}), use_container_width=True)

        st.subheader("Carte favorite")
        st.dataframe(dff["Carte_Favorite"].value_counts().reset_index().rename(
            columns={"index":"Carte","Carte_Favorite":"Nb joueurs"}), use_container_width=True)

    st.markdown("---")
    st.subheader("Moyenne par ville")
    st.dataframe(
        dff.groupby("Ville")[["Heures_Moy","Parties_Semaine","Niveau_Stress"]].mean().round(2),
        use_container_width=True
    )

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 3 — Graphiques
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tab3:

    col1, col2 = st.columns(2)

    # BAR CHART — joueurs par ville
    with col1:
        st.subheader("📊 Bar Chart — Joueurs par ville")
        fig, ax = plt.subplots()
        ville_count = dff["Ville"].value_counts()
        ax.bar(ville_count.index, ville_count.values, color="crimson")
        ax.set_xlabel("Ville")
        ax.set_ylabel("Nombre de joueurs")
        ax.set_title("Nombre de joueurs par ville")
        plt.xticks(rotation=45, ha="right")
        st.pyplot(fig)

    # PIE CHART — types de joueurs
    with col2:
        st.subheader("🥧 Pie Chart — Types de joueurs")
        fig, ax = plt.subplots()
        type_count = dff["Type_Joueur"].value_counts()
        ax.pie(type_count.values, labels=type_count.index, autopct="%1.1f%%",
               colors=["#c0392b","#f39c12","#8e44ad","#27ae60"])
        ax.set_title("Repartition des types de joueurs")
        st.pyplot(fig)

    col3, col4 = st.columns(2)

    # HISTOGRAM — distribution heures de jeu
    with col3:
        st.subheader("📉 Histogram — Heures de jeu")
        fig, ax = plt.subplots()
        ax.hist(dff["Heures_Moy"], bins=12, color="darkorange", edgecolor="white")
        ax.set_xlabel("Heures par partie")
        ax.set_ylabel("Nombre de joueurs")
        ax.set_title("Distribution des heures de jeu")
        st.pyplot(fig)

    # SCATTER PLOT — heures de jeu vs conflits
    with col4:
        st.subheader("🔵 Scatter Plot — Heures de jeu vs Parties/semaine")
        fig, ax = plt.subplots()
        colors = ["crimson" if c == "Yes" else "steelblue" for c in dff["Conflit"]]
        ax.scatter(dff["Heures_Moy"], dff["Parties_Semaine"], c=colors, alpha=0.6)
        ax.set_xlabel("Heures par partie")
        ax.set_ylabel("Parties par semaine")
        ax.set_title("Heures de jeu vs Parties/semaine\n(rouge = conflit)")
        st.pyplot(fig)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 4 — Analyse (5 questions)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tab4:

    # Q1
    st.subheader("Q1 — Plus on joue, plus il y a de disputes ?")
    q1 = dff.groupby("Parties_Semaine")["Conflit"].apply(
        lambda x: (x == "Yes").mean() * 100).reset_index()
    q1.columns = ["Parties_Semaine", "Taux_Conflit (%)"]
    fig, ax = plt.subplots()
    ax.plot(q1["Parties_Semaine"], q1["Taux_Conflit (%)"], color="crimson", marker="o")
    ax.set_xlabel("Parties par semaine")
    ax.set_ylabel("Taux de conflit (%)")
    ax.set_title("Plus on joue, plus on se dispute ?")
    ax.grid(True, linestyle="--", alpha=0.5)
    st.pyplot(fig)
    st.info("💡 Les joueurs tres intensifs (15+ parties/semaine) ont plus de conflits.")

    st.markdown("---")
    col1, col2 = st.columns(2)

    # Q2
    with col1:
        st.subheader("Q2 — Hommes ou femmes plus competitifs ?")
        q2 = dff.groupby("Sexe").agg(
            Rage_Quit=("Rage_Quit", lambda x: (x == "Yes").mean() * 100),
            Conflit=("Conflit", lambda x: (x == "Yes").mean() * 100)
        ).round(1)
        fig, ax = plt.subplots()
        x = range(len(q2))
        ax.bar([i - 0.2 for i in x], q2["Rage_Quit"], width=0.4,
               label="Rage Quit", color="crimson")
        ax.bar([i + 0.2 for i in x], q2["Conflit"], width=0.4,
               label="Conflit", color="darkorange")
        ax.set_xticks(list(x))
        ax.set_xticklabels(q2.index)
        ax.set_ylabel("Taux (%)")
        ax.set_title("Competitivite par sexe")
        ax.legend()
        st.pyplot(fig)

    # Q3
    with col2:
        st.subheader("Q3 — Le jeu affecte-t-il le sommeil ?")
        q3 = dff.groupby("Sommeil_Affecte")["Heures_Moy"].mean().round(2)
        fig, ax = plt.subplots()
        colors_q3 = ["steelblue" if i == "No" else "crimson" for i in q3.index]
        ax.bar(q3.index, q3.values, color=colors_q3)
        ax.set_xlabel("Sommeil affecte")
        ax.set_ylabel("Heures de jeu moyennes")
        ax.set_title("Heures de jeu selon impact sommeil")
        for i, v in enumerate(q3.values):
            ax.text(i, v + 0.05, str(v), ha="center", fontweight="bold")
        st.pyplot(fig)
        st.info("💡 Ceux dont le sommeil est affecte jouent plus longtemps.")

    st.markdown("---")

    # Q4
    st.subheader("Q4 — Quelle ville joue le plus a la Chkoba ?")
    q4 = dff.groupby("Ville")["Parties_Semaine"].mean().sort_values(ascending=True).round(2)
    fig, ax = plt.subplots()
    ax.barh(q4.index, q4.values, color="steelblue")
    ax.set_xlabel("Parties par semaine (moyenne)")
    ax.set_title("Intensite de jeu par ville")
    for i, v in enumerate(q4.values):
        ax.text(v + 0.1, i, str(v), va="center")
    st.pyplot(fig)

    st.markdown("---")

    # Q5
    st.subheader("Q5 — Le fameux 7 Dinari provoque-t-il des conflits ?")
    q5 = dff.groupby("Carte_Favorite")["Conflit_7_Dinari"].apply(
        lambda x: (x == "Yes").mean() * 100).round(1).sort_values(ascending=False)
    fig, ax = plt.subplots()
    bars = ax.bar(q5.index, q5.values, color=["gold" if i == "7 Dinari" else "gray" for i in q5.index])
    ax.set_xlabel("Carte favorite")
    ax.set_ylabel("Taux de conflit 7 Dinari (%)")
    ax.set_title("Le 7 Dinari : source de conflits ?")
    plt.xticks(rotation=30, ha="right")
    for i, v in enumerate(q5.values):
        ax.text(i, v + 0.5, f"{v}%", ha="center", fontsize=8)
    st.pyplot(fig)
    st.warning("🔥 Les amateurs du 7 Dinari provoquent des conflits dans la grande majorite des cas !")

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 5 — Quiz : Quel joueur es-tu ?
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tab5:
    st.subheader("🎮 Quel type de joueur Chkoba es-tu ?")
    st.write("Reponds aux questions pour decouvrir ton profil !")
    st.markdown("---")

    with st.form("quiz"):
        heures   = st.slider("⏱️ Combien d'heures tu joues par partie ?", 0.5, 6.0, 2.0, 0.5)
        parties  = st.slider("📅 Combien de parties par semaine ?", 1, 21, 5)
        disputes = st.selectbox("⚡ Tu te disputes pendant le jeu ?",
                                ["Jamais", "Parfois", "Souvent", "Tout le temps"])
        rage     = st.selectbox("😤 Tu rage quit ?",
                                ["Non jamais", "Rarement", "Parfois", "Toujours"])
        carte    = st.selectbox("🃏 Ta carte favorite ?",
                                ["7 Dinari", "Settebello", "1 Coppe",
                                 "Re di Denari", "7 Bastoni", "Asso", "7 Spade"])
        sommeil  = st.radio("😴 Le jeu affecte ton sommeil ?", ["Non", "Oui"])
        ok       = st.form_submit_button("🔍 Voir mon profil !")

    if ok:
        score = 0
        if heures >= 4:    score += 3
        elif heures >= 2:  score += 1

        if parties >= 15:  score += 3
        elif parties >= 8: score += 2

        d_map = {"Jamais": 0, "Parfois": 1, "Souvent": 2, "Tout le temps": 3}
        score += d_map[disputes]

        r_map = {"Non jamais": 0, "Rarement": 1, "Parfois": 2, "Toujours": 3}
        score += r_map[rage]

        if carte == "7 Dinari": score += 3
        if sommeil == "Oui":    score += 1

        st.markdown("---")
        if score <= 3:
            st.success("😌 Tu es un **Calm Player** !")
            st.write("Tu joues pour le plaisir. Tu ne t'enerves jamais, meme quand on te vole le 7 Dinari. Respect !")
        elif score <= 7:
            st.info("🧠 Tu es un **Strategic Killer** !")
            st.write("Tu calcules chaque coup. Tu ne parles pas beaucoup mais tout le monde sait que tu es dangereux.")
        elif score <= 11:
            st.warning("🔥 Tu es un **Cafe Monster** !")
            st.write("Tu joues tous les jours au cafe du quartier. Ton cafe est froid mais toi tu bouilles !")
        else:
            st.error("🃏 Tu es un **7 Dinari Addict** !")
            st.write("Le 7 Dinari c'est ta raison de vivre. Tu as provoque au moins 3 disputes cette semaine. Legende vivante.")

        st.markdown(f"**Ton score de competitivite : {score} / 16**")
        st.progress(score / 16)

