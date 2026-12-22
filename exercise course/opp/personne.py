class Personne :
    def __init__(self , nom , age , ville):
        self.nom = nom
        self.age = age
        self.ville = ville

    def se_présenter (self):
        print(f"Je m'appelle {self.nom}, j'ai {self.age} ans et je vis à {self.ville}")

personne1 = Personne("Hamza" , 17 , "Tanger")
personne2 = Personne("Ali" , 19 , "Tanger")
personne1.se_présenter()
personne2.se_présenter()

