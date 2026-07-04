from modules.algorithmes_vraisemblance import *
from modules.nucleotide import *
from modules.arbres import *

alpha = 0.01
beta = alpha/2
P = creer_matrice_transition(alpha, beta)

sequences_P2Q3 = {
    "Gorilla": "tttttttaggtcttcctgacacaaaaaccgcgccacctggtattgtgcgttaactcgctgggtagttaactgacgcactacgctcacatggttttgtaaa",
    "Human": "ctggatgatgccacacctaaattaaagatgagttgttgagtaaactggttcagttccccacgcggttatctagtgcccaactttcgagagggacgattgg",
    "Chimp": "gagttttagggcctagctaggctaggtccgaattgacgagcgaactggctcacttaatcagggaataatccagtgcccaaccctcgagaggtagggtgag",
}
max_a = -np.inf
dmax_a = 0
max_b = -np.inf
dmax_b = 0
for d in range(1, 26):

    tree_P2Q3a = PTNode(
        None,
        None,
        PTNode("Chimp", 25),
        PTNode(None, d, PTNode("Human", 25 - d), PTNode("Gorilla", 25 - d)),
    )

    tree_P2Q3b = PTNode(
        None,
        None,
        PTNode("Gorilla", 25),
        PTNode(None, d, PTNode("Human", 25 - d), PTNode("Chimp", 25 - d)),
    )

    P1 = vraisemblance_arbre(tree_P2Q3a, 100, sequences_P2Q3, U, P)
    P2 = vraisemblance_arbre(tree_P2Q3b, 100, sequences_P2Q3, U, P)
    if P1 > max_a:
        max_a = P1
        dmax_a = d
    if P2 > max_b:
        max_b = P2
        dmax_b = d

print(f"Arbre A, d = {dmax_a} maximise la vraisemblance = {max_a}")
print(f"Arbre B, d = {dmax_b} maximise la vraisemblance = {max_b}")