class Rectangle :
    def __init__(self , largeur , longueur):
        self.largeur = largeur
        self.longueur = longueur

    def calculer_aire(self):
        print(self.largeur * self.longueur)

    def calculer_périmetre(self):
        print( (self.largeur + self.longueur ) * 2)


rectangle1 = Rectangle(15 , 7.5)
rectangle2 = Rectangle(10 , 5)
rectangle1.calculer_aire()
rectangle1.calculer_périmetre()
rectangle2.calculer_aire()
rectangle2.calculer_périmetre()

        