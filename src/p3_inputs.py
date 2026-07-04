import random
from modules.arbres import *

# ce module permet de generer les imputs pour la questions 3
# il contient un dictionnaire pour retrouver les sequences
# ainsi que un arbre arbitraire. On peut aussi generer un arbre aleatoire

longueur_sequences_P3 = 200
sequences_P3 = {
    "Virus0": "cattgagattgccttataccgctgcccccacttgttttgctcccttttgagtcaacgtagttgacgagggtggtatacgatgtacgagccgagtgcgaccgtcctttctgtccctagccacaatggttgaagcatcagcatactggaggtcaatagaaccatccaacgcaatcgctagttcttgtatacgtcgacgataa",
    "Alger": "aatccgaagagctctactgcaccactgctacttatattgcgccagtctggatggactttaattccggagtacctatgctgcgtaccagacgagtccggcggtacctttgatcaccgggcgcgatggtcgaagcattactggagcgaaggactacgggattaccttatgctcttgttggagaccggagggtcagccgacta",
    "Amsterdam": "cattgggatggcatgataccggttccttcacttattctgcgccaatgtggatcgacgaagaattcggcatcagtctgtgccgtgccagccgtgtgcggcagttcttcccgtccctagacacatcgcttgaagcatctccgtaacgaacgaccatagaatcaacctgagcccgcgctagttcctagagatttcgacgataa",
    "Belfast": "cattcctattgcttgagggcggatcccccccttcgggcccgcccgcgcaaaccgacttaggtgtaggaggtaggaagtgacgcgccatacgtgtgaggcagatctttcggggcttacgccaaatggctggttcctcccagcatcgaaggggaatagtctcaccgagaactcgcgctactttccagatatatcggcgatta",
    "Bologne": "cacgagaatggctttttatgggctctgctacttattttgcgcaagtgcagatggattcggatgccggagtcagtatgcagcgcactagcggagtgcggcggcccatgcgagcaccgaacgcaatggtcgaagcactagcgaaaagaaggaatccacgataatctattccccgcgctaatctctagagattgcgtcgataa",
    "Bruxelles": "cattgggatgactttataccggttccgccacttattttgcgccaatgtgggtctacgtagatgtcggcgtcagtctgtgacgtgccagccgtctgcggcgctcctttccgtccctaggcgcaatgattgaagcatcaccgtaacgaaggaccatagaatcatgcagagcccgcgctagttcctggatatttcgacgataa",
    "Casablanca": "aatgctagaacctctatagcacctctgctagtgataatgcgtctctctcgatggactttaatgcgggagaattgatgcgacggacccgacgagtgccagggtccctagcagaaccgaacgcgatggtcgagacattaccacgaggaagtagaatccggtaatccagtgctttcggtcgcgagtgggaagtcagccgatga",
    "Cork": "cattcaaattgcctgagggagggtcccccccttcgggcccgtcagcgcaacccgagttgggtgtcagaggtgggaagtgatgcgccatacgtgtggggcggatctttagggccttacgccaaatggtaggatcaggccagtatcggaaggggaccgtcccaccgagaactcgcgctactttccagatatttcgctgatta",
    "Dublin": "cattcaaattgcttgagaccggatcccctccttcgggcccgctagcgcaactcgacttgggtgtcggaggtgggaagtgacgcgccatacgtgtgaggcggggctttcgggccttacgccaaatgattggatcagcccagtatcggagggggatagactcaccgagaactcgtgctactttccagatatatcggcgatta",
    "Edimbourg": "cattcagattgttttatatcgaatcccctccctcggtcccgctcgggatggtcgacttgggtgtctgggcgagtccgtgacgcgccatacgtgtgatgctgtgctttcgggtcccatgtgaaatgcgttaatcattacagtacctgggagcgatagacccgtcgagaacctgcgctagttcccaggtatattggcgataa",
    "Glasgow": "cattgagagtgctttgtatcggatcccctccttaggtcccgctcatgaaggtcaacttgggtttctgggcgagtccgtgacgtgccatacgtgtggtgctgtgcgttcgagtcctatgtaaaatgagtgaatcatcacagtaactgggagcgatagaatcgttgagaacctgcacttgttcttaggtatatcggcgatag",
    "Lilles": "cattgggatggttgtctgtgggtttctccatttgttttgcgctcgtatgggtccacgtagaggccgcaatcagcctgtgacgtgccagccgtgcgtggtggtcgaggacgtccatggacgcaaaggccgaagcgccaccgaaacgaaggaccatagcaccatccagtacccgcgctagttcccagatatttaggggacaa",
    "Ljubljana": "catgcaaatggctttatcccggctctgcagcttattgtgcgcaaatgcagatggactaggatgcccgagtctgtatgtcgagtactagcgaagtgcggcggaccttgcgagccccaaacacaatggtcgaagcataagcggaacgctggaacacaggatcatccgctccccgcgctaatctctagagattgcgtcgatta",
    "Londres": "cactaagatcactttaccttggttccttcacttagaaacaccgcatgtatgtcgacttagttgtcgggggaggtcagcgatccgccagtactgcgcggccagtctttcagttcccaggggcaatgattgtagcgtgactgtaacggaggtccacggaatcctccagagcccgcgctctttccttgatatagcggcgataa",
    "Manchester": "tattgagattactttacatcggttccctcacttaagaaccacccatgcagacaaacttagttggcgggggtggtctgcgataggccagtcgtgtgcggccgttatctcagttctgaggagcaaagagtggagcgataccatactgtagcgtcacagaatcatccaccgcccgcgctaactccttgatatagcggcgaaaa",
    "Marrakech": "aatactagaacctctatcgcacctctgctagtggtaatgcgtctctctcgatggtctttaatgcgggagaattgatgcgtcggacccgacgcgtgccagggtccctaggagaaccgaactcgatggtcgagacatcaccaggaggaagtagaatccggtactccagagctttccgttgcgagtggggagtctgccgatga",
    "Marseille": "cattggaacggctttatatcacctcggctactcattttgcgcccttggggatggacgtggatgccggtgtcactatgtgacgtgcgagccgagtgcggcggtcgttgccgtctccggacgcaatggtggaagcatcaccgaaacgaaggaatataggactatccagtccccgcgcaagtttccagagatttcgccgatta",
    "Milan": "catgggaatggctttatatcggctctaccacttattttgcgtcagtgcagatggacttggatgccggagtcagtatgcggcgtactagccgagcgcgccggtccctgcgatcaccggacgctatggtcggagcattaccgaaacgaaggaatataggatcatctactccctgcgctagcctctatacattacgccgatta",
    "Paris": "catcggaatggctttctattacctcggctacttattttgcgcccgtgcggatagacgtggatgccggagtcagtatgtgacgtgccagccgagttcggcagtccttagcgtcaccgaacgcaatggtcgaagcatcaccgaaacgaagggatataggatgatccagtcaccgcgttagttcctagagatttcgccgatta",
    "Tunis": "aatgcgagaacctttatagcatctctgttagtgataacgcgtcactctggatgggctctaatgcgcgagaattgatagggcggaccagacgagtgcaagggtcccttcgagagcggaacgcaatggtccagacgttaccgaaacgaaggaaaattggggaattcaatgctttcggtgtttagcggagagtccgccgatga",
    "Venise": "cacgagaatggcttgatatgggctctgctacttattttgcgccagtgcagatggactaggctgccggagtcagtatgcagcgtactagcggagtgcggcggcccgtgcgcgcactgaacgcaatgttcgaagcactagcgaaaccaaggaataaaggataatctattccccgcgctaatctctagagattgcgtcgatta",
}
noms = [
    "Virus0",
    "Alger",
    "Amsterdam",
    "Belfast",
    "Bologne",
    "Bruxelles",
    "Casablanca",
    "Cork",
    "Dublin",
    "Edimbourg",
    "Glasgow",
    "Lilles",
    "Ljubljana",
    "Londres",
    "Manchester",
    "Marrakech",
    "Marseille",
    "Milan",
    "Paris",
    "Tunis",
    "Venise"
]
arbre_arbitraire = PTNode(
    "ROOT",
    None,
    PTNode("Virus0", 5),  # Outgroup
    PTNode(
        "N20", 5,
        PTNode(
            "N10", 5,
            PTNode(
                "N6", 5,
                PTNode(
                    "N2", 5,
                    PTNode("Amsterdam", 5),
                    PTNode("Belfast", 5)
                ),
                PTNode(
                    "N3", 5,
                    PTNode("Casablanca", 5),
                    PTNode("Dublin", 5)
                )
            ),
            PTNode(
                "N7", 5,
                PTNode(
                    "N4", 5,
                    PTNode("Londres", 5),
                    PTNode("Paris", 5)
                ),
                PTNode(
                    "N5", 5,
                    PTNode("Ljubljana", 5),
                    PTNode("Venise", 5)
                )
            ),
        ),
        PTNode(
            "N19", 5,
            PTNode(
                "N15", 5,
                PTNode(
                    "N11", 5,
                    PTNode("Alger", 5),
                    PTNode("Bologne", 5)
                ),
                PTNode(
                    "N12", 5,
                    PTNode("Bruxelles", 5),
                    PTNode("Cork", 5)
                )
            ),
            PTNode(
                "N16", 5,
                PTNode(
                    "N13", 5,
                    PTNode("Edimbourg", 5),
                    PTNode("Glasgow", 5)
                ),
                PTNode(
                    "N14", 5,
                    PTNode("Lilles", 5),
                    PTNode(
                        "N18", 1,
                        PTNode("Manchester", 4),
                        PTNode(
                            "N17", 1,
                            PTNode("Marrakech", 3),
                            PTNode(
                                "N21", 1,
                                PTNode("Marseille", 2),
                                PTNode(
                                    "N22", 1,
                                    PTNode("Milan", 1),
                                    PTNode("Tunis", 1)
                                )
                            )
                        )
                    )
                )
            )
        )
    )
)
# generer un sous arbre aleatoire pour n feuilles donnees
def generer_sous_arbre_aleatoire(noms, minLength, maxLength):
    n = len(noms)
    if n == 1:
        return PTNode(noms[0], random.randint(minLength, maxLength), None, None)

    r = random.randint(1, n-1)
    noeud = PTNode(
        None,
        random.randint(minLength, maxLength),
        generer_sous_arbre_aleatoire(noms[0:r], minLength, maxLength),
        generer_sous_arbre_aleatoire(noms[r:n], minLength, maxLength)
    )
    return noeud

# genere un arbre aleatoire pour le probleme de la partie 3
# placer le nom de l'outgroup en premier
def generer_arbre_aleatoire_avec_outgroup(noms, minLength, maxLength):
    virus = noms[0]
    villes = noms[1:]
    random.shuffle(villes)
    n = len(noms)
    arbre = PTNode(
        "ROOT",
        None,
        PTNode(     # noeud de gauche est le virus
            virus,
            random.randint(minLength, maxLength),
            None,
            None
        ),
        generer_sous_arbre_aleatoire(noms[1:], minLength, maxLength)
    )
    return arbre

# genere un arbre aleatoire pour le probleme de la partie 3
def generer_arbre_aleatoire(noms, minLength, maxLength):
    random.shuffle(noms)
    n = len(noms)
    if n == 1:
        return PTNode("ROOT", random.randint(minLength, maxLength), None, None)

    r = random.randint(1, n-1)
    arbre = PTNode(
        "ROOT",
        random.randint(minLength, maxLength),
        generer_sous_arbre_aleatoire(noms[0:r], minLength, maxLength),
        generer_sous_arbre_aleatoire(noms[r:n], minLength, maxLength)
    )
    return arbre