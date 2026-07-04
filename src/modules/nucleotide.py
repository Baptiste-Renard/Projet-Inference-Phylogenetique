import random
import numpy as np
from enum import Enum

U = [1/4, 1/4, 1/4, 1/4]

def creer_matrice_transition(alpha, beta):
    arr = [
        [1 - alpha - 2 * beta, beta, alpha, beta],
        [beta, 1 - alpha - 2 * beta, beta, alpha],
        [alpha, beta, 1 - alpha - 2 * beta, beta],
        [beta, alpha, beta, 1 - alpha - 2 * beta]
    ]

    return np.array(arr)

class Nucleotide(Enum):
    A = 0
    C = 1
    G = 2
    T = 3

class Nucleotide_kimura:
    def __init__(self, alpha, beta, nucleotide=None):
        if nucleotide == None:
            self.nucleotide = random.choice(list(Nucleotide))
        else:
            self.nucleotide = nucleotide
        self.alpha = alpha
        self.beta = beta
        self.P = [
            [1 - alpha - 2 * beta, beta, alpha, beta],
            [beta, 1 - alpha - 2 * beta, beta, alpha],
            [alpha, beta, 1 - alpha - 2 * beta, beta],
            [beta, alpha, beta, 1 - alpha - 2 * beta]
        ]

    def evoluer(self):
        probabilites = self.P[self.nucleotide.value]
        nouvNucleotide = random.choices(list(Nucleotide), weights=probabilites, k=1)[0]
        self.nucleotide = nouvNucleotide
