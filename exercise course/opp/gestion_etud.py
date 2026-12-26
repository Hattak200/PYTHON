class Etudiant :
    def __init__(self , nom):
        self.nom = nom
        self.notes = []


    def ajouter_note(self , note ):
            if note >= 0 and note <= 20 :
                self.notes.append(note)


    def calculer_moyenne(self):
        if len(self.notes) > 0 :
            print(f"le moyenne des notes de l'etudiant {self.nom} est {sum(self.notes) / len(self.notes)}")
        else :
             print("aucune note disponible")


    def afficher_notes(self):
         print(f"les notes de l'etudiant {self.nom} est {self.notes}")


    def afficher_validation(self):
        if (sum(self.notes) / len(self.notes)) >= 10 :
              print("tu es validé")
        else :
             print("tu n' a pas validé")


etudiant1 = Etudiant("Hamza")
etudiant1.ajouter_note(20)
etudiant1.ajouter_note(18.5)
etudiant1.ajouter_note(19)
etudiant1.calculer_moyenne()
etudiant1.afficher_notes()
etudiant1.afficher_validation()
