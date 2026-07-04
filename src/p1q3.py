import numpy as np
from modules.nucleotide import Nucleotide

t = 5
# Matrice de transition d'une chaîne réversible
Prev = [
    [0.8860516969572614, 0.04737184130589218, 0.03104758075742727, 0.03552888097941914],
    [0.011842960326473046, 0.91799183092612, 0.023685920652946092, 0.04647928809446081],
    [0.01552379037871363, 0.04737184130589217, 0.901575487335975, 0.035528880979419135],
    [0.011842960326473044, 0.061972384125947765, 0.02368592065294609, 0.9024987348946332]
]
matrice = np.array(Prev)
matrice_t = np.linalg.matrix_power(matrice, t)  # matrice puissance t

s1 = [
    Nucleotide.C,
    Nucleotide.C,
    Nucleotide.A,
    Nucleotide.T,
]
s2 = [
    Nucleotide.C,
    Nucleotide.C,
    Nucleotide.G,
    Nucleotide.T,
]
l = len(s1)

# calcul de u (distribution invariante)

pT = matrice.T
A = np.zeros((5, 4))
for m in range(5):
    for n in range(4):
        if m == 4:
            A[m][n] = 1
        else:
            A[m][n] = pT[m][n]
            if m == n:
                A[m][n] -= 1

b = np.zeros((5, 1))

b[4] = 1

u = np.linalg.lstsq(A, b, rcond=None)[0]

# calcul de la P(S_0 = s, S_t = s')
P1 = 1.0
for i in range(l):
    P1 *= matrice_t[s1[i].value, s2[i].value]

for i in range(l):
    P1 *= u[s1[i].value]

# calcul de la P(S_0 = s', S_t = s)
P2 = 1.0
for i in range(l):
    P2 *= matrice_t[s2[i].value, s1[i].value]

for i in range(l):
    P2 *= u[s2[i].value]

print(f"P(S_0 = s, S_t = s') = {P1}, P(S_0 = s', S_t = s) = {P2}")
