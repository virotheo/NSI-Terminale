def successeur(self, noeud):
    if not Arbre(noeud).sad().est_vide():
        return Arbre(noeud).sad().rech_minimum()
    else:
        x = noeud 
        z = x.parent
        while z != None and z.gauche != x :
            x = x.parent
            z = z.parent
    if z == None:
        return None
    else:
        return z    
