from modules.algorithmes_vraisemblance import *
from modules.nucleotide import *
from modules.arbres import *

tree_P2Q2 = PTNode(
    "ROOT",
    None,
    PTNode(
        "N3",
        2,
        PTNode(
            "N2", 6, PTNode("N1", 2, PTNode("S1", 1), PTNode("S2", 4)), PTNode("S3", 1)
        ),
        PTNode("S4", 9),
    ),
    PTNode("S5", 9),
)
sequences_P2Q2 = {
    "S1": "aatta",
    "S2": "aatca",
    "S3": "aacca",
    "S4": "aaaca",
    "S5": "aacca",
}

tree_P2Q1a = PTNode("ROOT", None, PTNode("S1", 1), PTNode("S2", 4))
tree_P2Q1b = PTNode("ROOT", None, PTNode("S1", 3), PTNode("S2", 2))
sequences_P2Q1 = {"S1": "ccat", "S2": "ccgt"}

alpha = 0.01
beta = alpha/2
P = creer_matrice_transition(alpha, beta)
print(f"Test de l'algorithme sur l'arbre a de la question 1\tresultat : {vraisemblance_arbre(tree_P2Q1a, 4, sequences_P2Q1, U, P)}")
print(f"Test de l'algorithme sur l'arbre b de la question 1\tresultat : {vraisemblance_arbre(tree_P2Q1b, 4, sequences_P2Q1, U, P)}")
print(f"Test de l'algorithme sur l'arbre donné\t\t\tresultat : {vraisemblance_arbre(tree_P2Q2, 5, sequences_P2Q2, U, P)}")

