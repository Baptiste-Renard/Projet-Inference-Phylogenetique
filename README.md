# Authors
 - Malaise Romain
 - Renard Baptiste

# Projet d'inférence phylogénétique

Ce dépôt contient un projet de math/informatique autour de l'inférence phylogénétique. L'objectif est de manipuler des modèles d'évolution de séquences, de calculer des vraisemblances d'arbres et de chercher un arbre phylogénétique plausible à partir de données nucléotidiques.

Le projet est organisé comme un travail de cours : les scripts sont séparés par partie/question, avec quelques modules communs pour les arbres, les nucléotides et les calculs de vraisemblance.

## Contenu

- `src/` : scripts Python du projet.
- `src/modules/` : code réutilisable pour les arbres, les nucléotides et les algorithmes de vraisemblance.
- `data/` : données CSV utilisées dans certaines questions.
- `enonce.pdf` : énoncé du projet.
- `report.pdf` : rapport final du projet.
- `Felsenstein81.pdf` : article de référence.
- `p1q4_graphe.pdf` et `comp.pdf` : sorties graphiques générées pendant le projet.

## Parties principales

### Partie 1

Travail sur les modèles d'évolution de nucléotides, notamment avec le modèle de Kimura. Les scripts simulent des mutations, calculent des probabilités de transition et produisent des graphiques pour comparer mutations réelles et différences observées.

Scripts concernés :

- `p1q3.py`
- `p1q4.py`
- `p1q5.py`

### Partie 2

Calcul de vraisemblance sur des arbres phylogénétiques. Cette partie implémente une version de l'algorithme de Felsenstein pour évaluer la probabilité de séquences observées sur un arbre donné.

Scripts concernés :

- `p2q1.py`
- `p2q2.py`
- `p2q3.py`

### Partie 3

Recherche d'un arbre phylogénétique par exploration de voisins. Le script modifie soit les longueurs de branches, soit la structure de l'arbre, puis accepte ou refuse les changements selon la vraisemblance obtenue.

Scripts concernés :

- `p3.py`
- `p3_inputs.py`
- `p3_test.py`
- `stats.py`

Les résultats de cette partie sont écrits dans `partie3_output/`, qui est ignoré par Git.

## Installation

Le projet utilise Python avec quelques dépendances simples :

```bash
pip install -r src/requirements.txt
```

Dépendances principales :

- `numpy`
- `matplotlib`

## Exécution

Depuis la racine du dépôt, il vaut mieux se placer dans `src/` pour lancer les scripts, car les imports sont pensés autour de ce dossier :

```bash
cd src
python p1q4.py
python p2q2.py
python p3.py
```

Certains scripts génèrent des fichiers PDF ou texte en sortie, par exemple des graphes ou le meilleur arbre trouvé sous forme Newick.

## Modules importants

- `modules/nucleotide.py` : modèle de nucléotides et matrice de transition.
- `modules/arbres.py` : représentation d'un arbre phylogénétique et export Newick.
- `modules/algorithmes_vraisemblance.py` : calcul de vraisemblance et log-vraisemblance d'un arbre.

## Note

Ce projet reste un rendu étudiant. Le code est surtout là pour montrer les raisonnements, les simulations et les algorithmes utilisés pendant le projet, pas pour fournir une bibliothèque complète d'inférence phylogénétique.
