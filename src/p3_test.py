from modules.algorithmes_vraisemblance import *
from modules.nucleotide import *
from modules.arbres import *
import random
import copy
from matplotlib import pyplot as plt
import os
from p3_inputs import *

# fonctions pour generer un voisin d'un arbre :

# obtenir tous les noeud d'un sous arbre
def obtenir_tous_noeud(noeud):
    if noeud.left == None and noeud.right == None:
        return [noeud]

    if noeud.left == None or noeud.right == None:
        print("arbre non binaire")
        exit()

    return [noeud] + obtenir_tous_noeud(noeud.left) + obtenir_tous_noeud(noeud.right)

# obtenir tous les noeud d'un sous arbre sans inclure la racine
def obtenir_tous_noeud_sauf_racine(noeud):
    if noeud == None:
        return []

    if noeud.left == None or noeud.right == None:
        return []

    return [] + obtenir_tous_noeud(noeud.left) + obtenir_tous_noeud(noeud.right)

# obtenir tous les noeud interne d'un sous arbre
def obtenir_tous_noeud_interne(noeud):
    if noeud == None:
        return []

    if noeud.left == None or noeud.right == None:
        return []

    return [noeud] + obtenir_tous_noeud_interne(noeud.left) + obtenir_tous_noeud_interne(noeud.right)

# obtenir tous les noeud interne d'un arbre sans inclure la recine
def obtenir_tous_noeud_interne_sauf_racine(noeud):
    if noeud == None:
        return []

    if noeud.left == None or noeud.right == None:
        return []

    return [] + obtenir_tous_noeud_interne(noeud.left) + obtenir_tous_noeud_interne(noeud.right)

# obtenir un noeud aleatoire sans inclure la racine
def noeud_aleatoire_sauf_racine(T):
    liste = obtenir_tous_noeud_sauf_racine(T)
    noeud = random.choice(liste)
    return noeud

# obtenir un noeud interne aleatoire d'un sous arbre sans inclure la racine
def noeud_interne_aleatoire_sauf_racine(T):
    liste = obtenir_tous_noeud_interne_sauf_racine(T)
    noeud = random.choice(liste)
    return noeud

# generer un voisin d'un arbre selon un des deux operateurs
def generer_voisin_garder_outgroup(T, pierre, vincent):
    Tp = copy.deepcopy(T)
    if(random.random() < vincent):
        # premier operateur
        noeud = noeud_aleatoire_sauf_racine(Tp)
        noeud.length = min(10, max(1, noeud.length + random.randint(-pierre, pierre)))
    else:
        # deuxieme operateur
        if Tp.right.left == None or Tp.right.right == None:
            print("generer_voisin() : Seul une autre séquence que l'outgroup, deuxième opération indéfinie")
            exit()

        # choisir un noeud interne different de la racine et un de ses fils
        noeud = noeud_interne_aleatoire_sauf_racine(Tp.right)

        fils_aleatoire = random.choice([noeud.left, noeud.right])
        parent = noeud.parent

        if parent.left == noeud:
            frere = parent.right
        else:
            frere = parent.left

        # echanger 'frere' et 'fils_aleatoire'
        if noeud.left == fils_aleatoire:
            noeud.left = frere
        else:
            noeud.right = frere

        fils_aleatoire.parent = parent
        frere.parent = noeud

        if parent.left == frere:
            parent.left = fils_aleatoire
        else:
            parent.right = fils_aleatoire

    return Tp

T = 5
resultats = []
x = range(T + 1)
def test(pierre, vincent):
    evolution_arbre = [None] * (T + 1)
    evolution_log_vraisemblance = [0.0] * (T + 1)

    evolution_arbre[0] = T0
    evolution_log_vraisemblance[0] = log_vraisemblance_arbre(T0, longueur_sequences_P3, sequences_P3, U, P)

    meilleur_arbre = T0
    meilleur_log_vraisemblance = evolution_log_vraisemblance[0]

    for t in range(1, T + 1):

        Tp = generer_voisin_garder_outgroup(evolution_arbre[t-1], pierre, vincent)
        lv = log_vraisemblance_arbre(Tp, longueur_sequences_P3, sequences_P3, U, P)
        a = min(1, math.exp(lv - evolution_log_vraisemblance[t-1]))
        u = random.random()
        if u <= a:
            evolution_arbre[t] = Tp
            evolution_log_vraisemblance[t] = lv
            if lv > meilleur_log_vraisemblance:
                meilleur_arbre = Tp
                meilleur_log_vraisemblance = lv
        else:
            evolution_arbre[t] = evolution_arbre[t-1]
            evolution_log_vraisemblance[t] = evolution_log_vraisemblance[t-1]

    # enregistrer les resultats
    meilleur_resultat = str(meilleur_log_vraisemblance) + "\n" + meilleur_arbre.toConstructor() + "\n" + meilleur_arbre.toNewick()

    sous_fichier = "partie3_output"
    os.makedirs(sous_fichier, exist_ok=True)
    file_path = os.path.join(sous_fichier, f"k={k}_plength={plength}_T={T}.txt")

    with open(file_path, "w") as file:
        file.write(meilleur_resultat)

    plt.plot(x, evolution_log_vraisemblance, label=f"k = {pierre}, p = {vincent}")


# parametres de simulation
alpha = 0.01
beta = alpha/2
T0 = arbre_arbitraire
# simulation
P = creer_matrice_transition(alpha, beta)
i = 0
for k in [3, 5, 7]:
    for plength in [0.2, 0.3, 0.5, 0.7]:
        test(k, plength)
        i += 1
        print(i)

# Ajouter des titres et des labels pour une meilleure compréhension
plt.title(f"Comparaison des paramètres")
plt.xlabel('Itérations')
plt.ylabel('Log vraisemblance')

# Ajouter une légende pour identifier chaque tableau
plt.legend()

# Afficher la grille (optionnel, mais souvent utile)
plt.grid(True)

# Afficher le graphique
plt.savefig("comp.pdf")