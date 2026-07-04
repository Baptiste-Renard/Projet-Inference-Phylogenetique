from modules.nucleotide import *
from matplotlib import pyplot as plt

nbExp = 10  # nombre d'experiences
l = 1000
nbPas = 1500
alpha = 0.0008
beta = alpha/2
compteurMutations = 0

# pour chaque experience nous retenons pour chaque pas
# le nombre de mutations reel et la difference avec la serie d'origine
compteursMutationsReel = [[0] * nbPas for _ in range(nbExp)]
difference = [[0] * nbPas for _ in range(nbExp)]

for e in range(nbExp):      # pour chaque experience
    compteurMutations = 0

    s = [None] * l
    for i in range(l):
        s[i] = Nucleotide_kimura(alpha, beta)

    s_init = [None] * l     # copie des nucleotides d'origine

    for i in range(l):
        s_init[i] = s[i].nucleotide

    for i in range(nbPas):      # pour chaque pas
        for j in range(l):      # pour chaque nucleotide
            prev = s[j].nucleotide
            s[j].evoluer()
            if prev !=  s[j].nucleotide:
                compteurMutations += 1

            if s[j].nucleotide != s_init[j]:
                difference[e][i] += 1

        compteursMutationsReel[e][i] = compteurMutations

# moyenner

moyenneMutationsReel = [0] * nbPas
moyenneDifference = [0] * nbPas

for i in range(nbPas):
    for e in range(nbExp):
        moyenneMutationsReel[i] += compteursMutationsReel[e][i]
        moyenneDifference[i] += difference[e][i]

    moyenneDifference[i] /= nbExp
    moyenneMutationsReel[i] /= nbExp

# grapher

plt.figure(figsize=(10, 6))
plt.plot(moyenneMutationsReel, moyenneDifference, lw=2)
plt.xlabel("Nombre de mutations réelles cumulées")
plt.ylabel("Nombre de différences avec la séquence initiale")
plt.title("Distance naïve en fonction du nombre de mutations réelles")
plt.grid(True)
plt.tight_layout()
plt.savefig("p1q4_graphe.pdf")
