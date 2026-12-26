class Livre :
    def __init__(self , titre , auteur):
        self.titre = titre
        self.auteur = auteur
        self.disponible = True


    def emprunter(self):
        if self.disponible == True :
            self.disponible = False
            print("livre emprunté avec succés")
        else :
            print("livre déja emprunté")


    def retourner(self):
        if self.disponible == False :
            self.disponible = True
            print("Merci ! pour retourné le livre")
        else :
            print("cet livre n'est pas emprunté")


    def afficher_info(self):
        print(f"le titre de livre est {self.titre} et l'auteur est {self.auteur}")


livre1 = Livre("SQL" , "Ali")
livre2 = Livre("Python" , "Goidon")
livre3 = Livre("Excel" , "Taylor")
livre1.emprunter()
livre1.retourner()
livre2.retourner()
livre3.afficher_info()
