import random

# Classe simple pour représenter un arbre phylogénétique (noeud)

# Pour visualiser un arbre de racine root, vous pouvez utiliser
# root.toNewick() pour générer une représenter newick de l'arbre que
# vous pouvez visualiser par exemple sur le site https://beta.phylo.io/

class PTNode:
    def __init__(self, name, length, treeleft=None, treeright=None):
        self.length = length
        self.name = name
        self.parent = None
        self.left = None
        self.right = None
        if treeleft != None:
            self.left = treeleft
            self.left.parent = self
        if treeright != None:
            self.right = treeright
            self.right.parent = self

    def toNewick(self):
        """output a newick representation of the tree"""
        namestr = ""
        if self.name != None:
            namestr += self.name
        if self.length != None:
            namestr += ":" + str(self.length)
        if self.left == None:
            return namestr
        if self.parent is None:
            namestr += ";"
        return "(" + self.left.toNewick() + "," + self.right.toNewick() + ")" + namestr

    def toConstructor(self):
        s = 'PTNode("'
        if self.name == None:
            s += "None"
        else:
            s += self.name
        s += '", '
        if self.length == None:
            s += "None"
        else:
            s += str(self.length)
        s += ", "
        if self.left == None:
            s += "None"
        else:
            s += self.left.toConstructor()
        s += ", "
        if self.right == None:
            s += "None"
        else:
            s += self.right.toConstructor()
        s += ")"
        return s

