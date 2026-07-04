from modules.arbres import *
import numpy as np
import math

# module pour caculer la vraisemblance d'un arbre

# permet de calculer le vecteur lsk pour chaque nucleotide d'un noeud d'un arbre
def calculer_lsk(n, l, sequences, P):
    if(n.right == None and n.right == None):
        # cas de base initialisation des feuilles
        lmatrice = [None] * l
        for site in range(l):
            # creer lsk de taille 4
            L = [0] * 4
            i = 0
            for nucleotide in ['a', 'c', 'g', 't']:
                if sequences[n.name][site] == nucleotide:
                    L[i] = 1
                i += 1

            lmatrice[site] = L

        return lmatrice

    # noeud interne
    lmatrice = [None] * l
    leftMatrice = calculer_lsk(n.left, l, sequences, P)
    rightMatrice = calculer_lsk(n.right, l, sequences, P)
    for site in range(l):
        L = [0] * 4
        for s in range(4):
            # somme fils gauche
            sum_gauche = 0.0
            for si in range(4):
                ti = n.left.length
                P_t = np.linalg.matrix_power(P, ti)
                sum_gauche += P_t[s][si] * leftMatrice[site][si]

            sum_droite = 0.0
            for sj in range(4):
                tj = n.right.length
                P_t = np.linalg.matrix_power(P, tj)
                sum_droite += P_t[s][sj] * rightMatrice[site][sj]

            L[s] = sum_gauche * sum_droite

        lmatrice[site] = L

    return lmatrice

def vraisemblance_arbre(root, l, sequences, U, P):
    matrice = calculer_lsk(root, l, sequences, P)
    tab = [0.0] * l
    for site in range(l):
        for nucleotide in range(4):
            tab[site] += U[nucleotide] * matrice[site][nucleotide]

    produit = 1.0
    for site in range(l):
        produit *= tab[site]

    return produit

def log_vraisemblance_arbre(root, l, sequences, U, P):
    matrice = calculer_lsk(root, l, sequences, P)
    tab = [0.0] * l
    for site in range(l):
        for nucleotide in range(4):
            tab[site] += U[nucleotide] * matrice[site][nucleotide]

    somme = 0.0
    epsilon = 1e-300
    for site in range(l):
        somme += math.log(max(tab[site], epsilon))

    return somme
