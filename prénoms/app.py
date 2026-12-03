# Data Visualization – Exercice pratique : tableau de bord interactif    20/11/2026 

# cd "/Users/balitamilia/Library/CloudStorage/OneDrive-UniversitédeParis/BUT 3/S5/DataViz/Prénoms" <- pour se mettre dans le bon dossier
# streamlit run app.py <- pour lancer l'app

#librairies
import pandas as pd              
import plotly.express as px      
import streamlit as st           
from pathlib import Path         # pour trouver le dossier où se trouve app.py



#------------------1) réglages de la page------------------------

st.set_page_config(page_title="Prénoms en France", layout="wide")

#couleur unique pour les graphiques à une seule série
COULEUR = "#2E6F9E"

#fond blanc et quadrillage simple pour les graphiques
STYLE = "plotly_white"


#---------------2) chargement + nettoyage des données----------------- 

@st.cache_data #lire le fichier en 1 seule fois
def charger_donnees():
    # on cherche le csv dans le même dossier que app.py (utile pour l'appli en ligne)
    chemin = Path(__file__).parent / "nat2022.csv"
    df = pd.read_csv(chemin, sep=";")

    df = df.dropna(subset=["preusuel"])                 # on supp les prénoms vides
    df = df[df["preusuel"] != "_PRENOMS_RARES"]         # on supp les prénoms rares regroupés
    df = df[df["annais"] != "XXXX"]                     # on supp les années "inconnues"

    df["annais"] = df["annais"].astype(int) # on met l'année en nombre entier

    df["sexe"] = df["sexe"].map({1: "Garçon", 2: "Fille"}) # on remplace 1 par garcon et 2 par fille

    df["preusuel"] = df["preusuel"].str.title()  # ex: MARIE devient Marie

    return df


df = charger_donnees()

#liste de toutes les années et de tous les prénoms
annees = sorted(df["annais"].unique())
tous_les_prenoms = sorted(df["preusuel"].unique())



#-----------------3) parametrage des graphiques (axe x, axe y, nombre affichés)-------------

def mise_en_forme(fig, debut, fin):

    fig.update_layout(separators=", ") #par ex : 2 000 au lieu de 2K ou 2,000 
    fig.update_yaxes(tickformat=",d", rangemode="tozero") # axe Y: nombres entiers et on commence à 0
    if fin - debut <= 15: # axe X : années entières, si période courte on affiche toutes les années
        fig.update_xaxes(tickformat="d", dtick=1)
    else:
        fig.update_xaxes(tickformat="d")
    return fig


#-----------4) Titre de l'app------------
st.title("Comment la popularité des prénoms a-t-elle évolué en France ?")
st.caption("Source : INSEE, fichier des prénoms 1900-2022. "
           "Les prénoms rares sont exclus. Avant 2013 les données n'incluent pas Mayotte.")

col_graphiques, col_filtres = st.columns([3, 1]) #graphiques à gauche, les filtres à droite

#--------------5) filtres (à droite)--------------
with col_filtres:
    st.header("Filtres")
    st.caption("Ces filtres s'appliquent à tous les graphiques.")

    # filtre : sexe
    choix_sexe = st.radio("Sexe", ["Tous", "Fille", "Garçon"])

    # filtre : année de début + année de fin
    debut = st.selectbox("Année de début", annees, index=0)
    annees_fin = [a for a in annees if a >= debut]
    fin = st.selectbox("Année de fin", annees_fin, index=len(annees_fin) - 1)

# on applique les filtres
data = df[(df["annais"] >= debut) & (df["annais"] <= fin)]
if choix_sexe != "Tous":
    data = data[data["sexe"] == choix_sexe]


#----------------6) graphiques ----------------

with col_graphiques:

    # ---- graphique 1 : évolution des prénoms choisis ----
    # choix des prénoms juste au-dessus du graphique
    # key="prenoms" permet de garder les prénoms choisis quand on change un filtre
    prenoms_choisis = st.multiselect("Choisis un ou plusieurs prénoms", tous_les_prenoms,
                                     default=["Marie", "Emma"], key="prenoms")

    if prenoms_choisis:
        # on garde les prénoms choisis et on additionne les naissances par année
        evol = (data[data["preusuel"].isin(prenoms_choisis)]
                .groupby(["annais", "preusuel"], as_index=False)["nombre"].sum())

        # courbe : une ligne par prénom
        fig1 = px.line(evol, x="annais", y="nombre", color="preusuel",
                       template=STYLE,
                       title=f"Évolution du nombre de naissances par prénom ({debut}-{fin})",
                       labels={"annais": "Année de naissance",
                               "nombre": "Nombre de naissances",
                               "preusuel": "Prénom"})

        # quand on survol on voit les valeurs de tous les prénoms pour l'année pointée
        fig1.update_layout(hovermode="x unified")

        fig1 = mise_en_forme(fig1, debut, fin)
        st.plotly_chart(fig1, use_container_width=True)
    else:
        st.info("Choisis au moins un prénom.")

    # ---- graphique 2 : top 10 des prénoms d'une année ----
    # choix de l'année juste au-dessus du graphique (dans la période choisie sur les filtres a gauche)
    annees_periode = [a for a in annees if debut <= a <= fin]
    annee = st.selectbox("Choisis l'année du classement", annees_periode,
                         index=len(annees_periode) - 1)
    st.caption("Les années proposées dépendent de la période choisie dans les filtres à droite.")

    # on additionne par prénom pour l'année choisie et on garde les 10 premiers
    top = (data[data["annais"] == annee]
           .groupby("preusuel", as_index=False)["nombre"].sum()
           .nlargest(10, "nombre")
           .sort_values("nombre"))   # tri pour avoir le plus grand en haut

    # barres horizontales avec la valeur écrite au bout de chaque barre
    fig2 = px.bar(top, x="nombre", y="preusuel", orientation="h",
                  template=STYLE,
                  color_discrete_sequence=[COULEUR],
                  title=f"Les 10 prénoms les plus donnés en {annee}",
                  labels={"nombre": "Nombre de naissances", "preusuel": "Prénom"})
    fig2.update_traces(texttemplate="%{x:,d}", textposition="outside")  # valeur au bout de la barre
    fig2.update_layout(separators=", ")                                  # 2 000 au lieu de 2,000
    fig2.update_xaxes(tickformat=",d")                                   # nombres entiers sur l'axe
    st.plotly_chart(fig2, use_container_width=True)

    # ---- graphique 3 : diversité des prénoms ----
    # on compte combien de prénoms différents sont donnés chaque année
    diversite = data.groupby("annais", as_index=False)["preusuel"].nunique()

    # courbe unique
    fig3 = px.line(diversite, x="annais", y="preusuel",
                   template=STYLE,
                   color_discrete_sequence=[COULEUR],
                   title=f"Diversité des prénoms : nombre de prénoms différents donnés chaque année ({debut}-{fin})",
                   labels={"annais": "Année de naissance",
                           "preusuel": "Nombre de prénoms différents"})
    fig3 = mise_en_forme(fig3, debut, fin)
    st.plotly_chart(fig3, use_container_width=True)
