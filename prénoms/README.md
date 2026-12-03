# Data Visualization : intégrité des visualisations et tableau de bord interactif

## Partie 1 : Intégrité des visualisations

![Tableau des règles 17 à 25](partie1.png)

## Partie 2 : Tableau de bord interactif

### Le jeu de données

J'ai choisi le fichier des prénoms de l'INSEE. Il contient les prénoms donnés aux enfants nés en France entre 1900 et 2022, avec le nombre de naissances par sexe et par année. J'ai utilisé le fichier national `nat2022.csv`.

Avant de faire les graphiques j'ai nettoyé un peu les données. J'ai enlevé les prénoms rares que l'INSEE regroupe sous `_PRENOMS_RARES` ainsi que les lignes où l'année est inconnue. J'ai aussi remplacé les codes 1 et 2 par Garçon et Fille pour que ce soit plus lisible.

### La question

Comment la popularité des prénoms a-t-elle évolué au fil des générations ?

### Ma démarche

J'ai voulu faire un tableau de bord simple avec trois graphiques qui répondent chacun à une partie de la question.

Le premier graphique est une courbe qui montre l'évolution du nombre de naissances pour un ou plusieurs prénoms. On choisit les prénoms juste au-dessus du graphique. Quand on passe la souris sur une année, on voit les valeurs de tous les prénoms choisis en même temps.

Le deuxième graphique est un classement des 10 prénoms les plus donnés sur une année. On choisit l'année juste au-dessus du graphique. Les années proposées dépendent de la période choisie dans les filtres.

Le troisième graphique montre le nombre de prénoms différents donnés chaque année. Il permet de voir si les parents choisissent des prénoms de plus en plus variés.

Les filtres à droite s'appliquent à tous les graphiques. On peut choisir le sexe (tous, fille ou garçon) et la période avec une année de début et une année de fin.

### Résultats et interprétation

Quand on regarde Marie sur toute la période, on voit que c'était un prénom extrêmement donné au début du 20e siècle et qu'il a beaucoup baissé ensuite. À l'inverse Emma est presque absente pendant longtemps puis devient très populaire dans les années 2000. Ça montre bien que les prénoms suivent des modes et qu'un prénom très courant à une époque peut presque disparaître à une autre.

Quand on compare le classement de 1950 avec celui de 2022, on voit que les prénoms du top 10 ne sont plus du tout les mêmes. On voit aussi que le premier prénom de 1950 était donné à beaucoup plus de bébés que le premier prénom de 2022. Aujourd'hui même les prénoms les plus populaires sont portés par une part plus petite des enfants.

Le graphique sur la diversité confirme cette idée. Le nombre de prénoms différents augmente fortement au fil du temps. Les parents choisissent donc des prénoms de plus en plus variés et il y a moins de prénoms dominants qu'avant.

Pour conclure, la popularité des prénoms a beaucoup changé en un siècle. On est passé d'une époque où quelques prénoms étaient donnés à énormément d'enfants à une époque où les choix sont beaucoup plus variés.

Il faut quand même garder quelques limites en tête. Les graphiques montrent des nombres de naissances et pas des pourcentages, donc ils dépendent aussi du nombre total de bébés nés chaque année. Les prénoms rares sont exclus, donc le nombre de prénoms différents est en réalité encore plus élevé. Enfin l'INSEE précise que les données avant 1946 ne sont pas complètes.

### Règles d'intégrité appliquées

**Règle 17 : échelle appropriée.** Les barres du classement partent de 0. Les axes verticaux des courbes commencent aussi à 0 pour ne pas exagérer les variations.

**Règle 18 : type de graphique.** J'ai utilisé des courbes pour les évolutions dans le temps et des barres pour comparer les prénoms d'une même année.

**Règle 20 : éviter les doubles axes.** Chaque graphique a un seul axe vertical, donc on ne compare jamais deux échelles différentes.

**Règle 22 : rapport hauteur/largeur cohérent.** Les graphiques prennent toute la largeur de la page avec une hauteur équilibrée, donc les variations ne sont ni écrasées ni exagérées.

**Règle 24 : cohérence des couleurs catégorielles.** Chaque prénom garde la même couleur sur le graphique 1. Les graphiques avec une seule série utilisent toujours le même bleu.

J'ai aussi fait attention à la lisibilité. Chaque graphique a un titre et des axes nommés, les nombres sont écrits en entier (2 000 et pas 2K), les années sont affichées sans décimales et la source est indiquée en haut de l'application.

## Contenu du dépôt

`app.py` contient le code de l'application.
`nat2022.csv` contient les données de l'INSEE.
`requirements.txt` contient les librairies à installer.
`partie1.png` contient le tableau de la partie 1 (fait sur Canva).
`README.md` est ce fichier.

## Lancer l'application

L'application utilise trois librairies Python : streamlit, pandas et plotly. Elles sont listées dans le fichier `requirements.txt`.

Il faut d'abord télécharger le dossier `prénoms` du dépôt. Le fichier `nat2022.csv` doit rester dans le même dossier que `app.py`, le code va le chercher tout seul.

On se place dans ce dossier puis on installe les librairies.

    cd chemin/vers/le/dossier/prénoms
    pip install -r requirements.txt

Ensuite on lance l'application.

    streamlit run app.py

L'application s'ouvre dans le navigateur.
## Application en ligne

L'application est disponible ici : [lien Streamlit](https://dataviz-prenoms.streamlit.app)

## Source

INSEE, [Fichier des prénoms depuis 1900](https://www.data.gouv.fr/datasets/fichier-des-prenoms-depuis-1900)

