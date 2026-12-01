def predecesseur(self, noeud):
    if not Arbre(noeud).sag().est_vide():
        return Arbre(noeud).sag().rech_maximum()
    else:
        x = noeud 
        z = x.parent
        while z != None and z.droite != x :
            x = x.parent
            z = z.parent
    if z == None:
        return None
    else:
        return z
