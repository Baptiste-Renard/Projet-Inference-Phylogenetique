import numpy as np
from modules.nucleotide import *

# calculer la vraisemblance d'un arbre a deux feuilles
def probabilite_arbre_2_sequences(s1, t1, s2, t2, P):
    if(len(s1) != len(s2)):
        return 0

    P1 = np.linalg.matrix_power(P, t1)
    P2 = np.linalg.matrix_power(P, t2)
    total_prob = 1.0

    for position_sequence in range(len(s1)):
        prob_position = 0.0

        for racine in Nucleotide:
            pi = U[position_sequence]
            p1 = P1[racine.value, s1[position_sequence].value]
            p2 = P2[racine.value, s2[position_sequence].value]
            prob_position += pi * p1 * p2

        total_prob *= prob_position

    return total_prob

alpha = 0.01
beta = alpha/2
P = creer_matrice_transition(alpha, beta)
P_5 = np.linalg.matrix_power(P, 5)

s1 = [
    Nucleotide.C,
    Nucleotide.C,
    Nucleotide.A,
    Nucleotide.T
]

s2 = [
    Nucleotide.C,
    Nucleotide.C,
    Nucleotide.G,
    Nucleotide.T
]
l = len(s1)

P1 = probabilite_arbre_2_sequences(s1, 1, s2, 4, P)
P2 = probabilite_arbre_2_sequences(s1, 3, s2, 2, P)
P3 = 1.0
for i in range(l):
    P3 *= P_5[s1[i].value, s2[i].value]

for i in range(l):
    P3 *= U[s1[i].value]
print(f"Probabilité de l'arbre 1: {P1}\nProbabilité de l'arbre 2: {P2}\nP(S_0 = s1, S_5 = s2): {P3}")
