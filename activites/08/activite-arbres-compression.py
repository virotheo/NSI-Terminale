class Noeud:
    def __init__(self, nom, nb_occu, fils_g, fils_d):
        self.nom = nom
        self.nb_occu = nb_occu
        self.fils_g = fils_g
        self.fils_d = fils_d

    def __str__(self):
        """
        Renvoie une chaîne contenant les données
        du noeud (nom et nombre d'occurences)
        """
        return '('+self.nom +',' + str(self.nb_occu) + ')'

def liste_occurences(chaine):
    dico = {}
    for c in chaine:
        if c in dico:
            dico[c] = dico[c] + 1
        else:
            dico[c] = 1
    liste_res = []
    for cle in dico:
        liste_res.append((cle,dico[cle]))      
    return liste_res

# Exemple : 
print(liste_occurences('julie fuit la pluie'))

# Exemple méthode insert :
l = [0,2,4]
l.insert(1, 8)
print(l)
def tri_liste(liste_a_trier):
    liste_triee = []
    for i in range(0, len(liste_a_trier)):
        element = liste_a_trier[i]
        j = 0
        while (j < len(liste_triee) and 
            element[1] >= liste_triee[j][1]):
            j=j+1
        liste_triee.insert(j, element)
    return liste_triee        

# Liste triée :
print(tri_liste(liste_occurences('julie fuit la pluie')))    

def conversion_en_noeuds(liste_tuples): #converti en liste de noeuds
    liste_noeuds = []
    for element in liste_tuples:
        liste_noeuds.append(Noeud(element[0],element[1]))
    return liste_noeuds    

def insere_noeud(noeud, liste_noeud):
    j = 0
    while j < len(liste_noeud) and noeud.nb_occu > liste_noeud[j].nb_occu:
        j = j + 1
    liste_noeud.insert(j,noeud)        

def construit_arbre(liste):
    while len(liste) > 1:
        noeud1 = liste.pop(0)
        noeud2 = liste.pop(0)
        nom_noeud_pere = noeud1.nom + "-" + noeud2.nom
        nb_occu__noeud_pere = noeud1.nb_occu + noeud2.nb_occu
        noeud_pere = Noeud(nom_noeud_pere, nb_occu__noeud_pere,noeud1,noeud2)
        insere_noeud(noeud_pere,liste)
    return liste[0]

# Question 10 : Il s'agit d'une structure binaire 
def compresse():
