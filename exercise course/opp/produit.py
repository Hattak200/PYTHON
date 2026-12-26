class Produit:
    def __init__(self,nom,prix):
        self.nom = nom
        self.prix = prix


    def modifier_prix(self,nouveau_prix):
        self.prix = nouveau_prix


    def appliquer_remise(self  , pourcentage):
        self.prix = self.prix - (self.prix * pourcentage / 100)


    def afficher_produit(self):
        print("produit :" , self.nom , "/ prix : " , self.prix)


produit1 = Produit("pc" , 6000)
produit1.afficher_produit()
produit1.modifier_prix(5000)
produit1.appliquer_remise(10)
produit1.afficher_produit()



