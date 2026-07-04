import numpy as np
import math
from modules.nucleotide import *

alpha = 0.01
beta = alpha/2

P = creer_matrice_transition(alpha, beta)

# generer deux une sequence inital et son evolution apres t pas de temps
def generer_sequences(l, t):
    s = [None] * l
    for i in range(l):
        s[i] = random.choice(list(Nucleotide))
    s_init = s.copy()

    P_t = np.linalg.matrix_power(P, t)

    s_final = []
    for nucleotide in s:
        ligne_transition = P_t[nucleotide.value]
        nouveau_nucleotide= np.random.choice(list(Nucleotide), p=ligne_transition) #Tire un nucléotique au hasard dans la liste en fonction des proba de ligne_transition
        s_final.append(nouveau_nucleotide)

    return s_init, s_final

# calcule la probabilite de passer de s1 a s2 en t pas des temps
def calculer_conjointure(s1, s2, t):
    P_t = np.linalg.matrix_power(P, t)
    p = 0.0
    for i in range(len(s1)):
        if(P_t[s1[i].value, s2[i].value] != 0):
            p += math.log2(P_t[s1[i].value, s2[i].value])
        p += math.log2(U[s1[i].value])

    return p

def tml(s1, s2, t):
    currentMax = -np.inf
    currentBestT = -1
    for i in range(1, 5 * t + 1):
        c = calculer_conjointure(s1, s2, i)
        if c > currentMax:
            currentMax = c
            currentBestT = i

    return currentBestT

t = 100
print(f"t à retrouver : {t}")

for l in [10, 50, 100, 500, 1000, 5000]:
    s_init, s_final = generer_sequences(l, t)
    res = tml(s_init, s_final, t)
    print(f"l = {l}, \tt* = {res}")