# Une même donnée, plusieurs interprétations : les émissions de CO2

## Problématique

Quels pays contribuent le plus aux émissions de CO2, et comment notre interprétation change-t-elle selon les indicateurs et les représentations graphiques utilisés ?

## Données

Les données viennent de Our World in Data (https://github.com/owid/co2-data). Pour chaque pays et chaque année, le fichier donne les émissions de CO2, la population et les émissions par habitant.

J'ai gardé seulement les colonnes utiles pour l'exercice. J'ai enlevé les lignes sans code iso parce que ce ne sont pas des pays. Ce sont des continents ou des groupes comme World ou Europe. J'ai aussi enlevé les lignes où le CO2 n'est pas renseigné. Pour les classements, je travaille sur l'année 2025 qui est la plus récente.

Le code est dans le notebook `co2.ipynb`.

## Deux visualisations, deux conclusions différentes

### Graphique 1, les émissions totales

![Graphique 1](images/graph1_total.png)

En regardant les émissions totales, la Chine arrive très loin devant avec environ 12 400 millions de tonnes en 2025. C'est presque 2,5 fois plus que les États-Unis qui sont deuxièmes. Derrière on retrouve l'Inde et la Russie. Avec ce graphique, on a envie de dire que c'est la Chine qui pollue le plus.

### Graphique 2, les émissions par habitant

![Graphique 2](images/graph2_habitant.png)

Avec exactement les mêmes données mais en divisant par la population, le classement change complètement. La Chine n'apparaît même plus dans le top 10. Le Qatar est premier avec 31,5 tonnes par habitant, suivi de pays comme Bahreïn, le Koweït ou les Émirats arabes unis. Ce sont surtout des petits pays producteurs de pétrole et de gaz. Le seul pays présent dans les deux classements est l'Arabie saoudite.

### Ce qui change les conclusions

Le choix de l'indicateur change complètement la réponse. En total c'est la Chine, et par habitant ce sont les pays du Golfe. La Chine émet beaucoup parce qu'elle a 1,4 milliard d'habitants, mais un Chinois émet beaucoup moins qu'un Qatari.

## Limites et risques de mauvaise interprétation

Le graphique 1 cache la population. Un grand pays émet forcément beaucoup au total, donc ce graphique peut faire croire que ses habitants polluent plus que les autres.

Le graphique 2 met en avant des tout petits territoires comme Brunei, Sint Maarten ou la Nouvelle-Calédonie. Leur poids dans les émissions mondiales est minuscule, mais ils paraissent aussi importants que de vrais grands émetteurs.

Les deux graphiques comptent le CO2 là où il est produit, pas là où les produits sont consommés. Une partie du CO2 de la Chine vient d'objets fabriqués pour l'Europe ou les États-Unis.

Un top 10 cache tous les autres pays, et on ne regarde qu'une seule année. Le Kosovo n'a pas de code iso dans le fichier, donc il a été retiré avec les régions. Il émet très peu, donc ça ne change pas les classements.

Les graphiques de base ont aussi des défauts de lecture. L'axe des pays n'a pas de nom, les noms de pays sont penchés et se chevauchent dans le graphique 2, et il n'y a aucune valeur écrite sur les barres.

## Versions améliorées

![Graphique 1 amélioré](images/graph1_total_ameliore.png)

![Graphique 2 amélioré](images/graph2_habitant_ameliore.png)

Pour le graphique 2, j'ai gardé seulement les pays de plus d'1 million d'habitants pour éviter que des tout petits territoires faussent le classement. C'est écrit en bas du graphique. J'ai aussi ajouté une ligne avec la moyenne mondiale de 4,6 tonnes par habitant, pour voir à quel point ces pays sont au-dessus. Avec ce filtre, on voit apparaître les États-Unis et l'Australie qui étaient cachés avant.

| Règle GoldenViz | Ce que j'ai fait |
|---|---|
| 1 Titre clair | Le titre explique seul ce que montre le graphique |
| 2 Étiquettes d'axes | Les deux axes ont un nom |
| 3 Clarté des unités | L'unité est écrite sur l'axe des valeurs |
| 4 Clarté de la légende | La légende explique la ligne de la moyenne mondiale |
| 5 Contexte d'annotation | La moyenne mondiale sert de repère dans le graphique 2 |
| 7 Étiquettes lisibles | Les barres sont horizontales, donc les noms de pays ne sont plus penchés |
| 9 Étiquetage direct | La valeur est écrite au bout de chaque barre |
| 10 Éviter le chartjunk | J'ai enlevé les bordures du haut et de droite |
| 12 Trier les barres | Le plus gros émetteur est en haut |
| 14 Précision décimale | Pas de décimale pour les totaux, une seule pour les valeurs par habitant |
| 24 Cohérence des couleurs | Les deux graphiques ont la même couleur |

## Vérification avec la bibliothèque GoldenViz

J'ai vérifié les graphiques avec la fonction `gv.check` de la bibliothèque GoldenViz.

| Graphique | PASS | WARNING | FAIL |
|---|---|---|---|
| Graphique 1 de base | 23 | 1 | 1 |
| Graphique 2 de base | 22 | 1 | 2 |
| Graphique 1 amélioré | 24 | 1 | 0 |
| Graphique 2 amélioré | 24 | 1 | 0 |

Les graphiques améliorés n'ont plus aucune erreur. Il reste un avertissement sur l'unité de l'axe y, mais cet axe contient des noms de pays. Il n'y a donc pas d'unité à mettre, c'est l'outil qui se trompe.

## Conclusion

Il n'y a pas une seule réponse à la question "quels pays émettent le plus de CO2". En total c'est la Chine, et par habitant ce sont les pays du Golfe. Un graphique seul peut donc donner une idée fausse. Il faut toujours préciser l'indicateur, l'année et les pays retenus pour ne pas déformer l'information.
