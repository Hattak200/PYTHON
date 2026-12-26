class CompteBancaire :
    def __init__(self ):
        self.solde = 0
        


    def deposer(self , new_solde ):
        self.solde += new_solde


    def retirer(self , ret_solde):
        if self.solde >= ret_solde: 
            self.solde -= ret_solde
        else :
            print("impossible avec ton solde")


    def afficher_solde(self):
        print(self.solde)


compte1 = CompteBancaire()
compte1.deposer(5000)
compte1.retirer(1000)
compte1.retirer(9000)
compte1.afficher_solde()