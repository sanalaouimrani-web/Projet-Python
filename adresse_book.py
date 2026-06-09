from contact import Contact

class AdressBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self, contact: Contact):
        self.contacts.append(contact)
        print("Contact ajouté avec succès !")
        return True

    def remove_contact(self, nom: str):
        for c in self.contacts:
            if c.nom == nom:
                self.contacts.remove(c)
                print("Contact supprimé avec succès !")
                return True
        print("Contact introuvable !")
        return False

    def display_contacts(self):
        if not self.contacts:
            print("Le carnet d'adresses est vide.")
        else:
            print("\nListe des contacts :")
            for i, contact in enumerate(self.contacts, 1):
                print(f"{i}. {contact}")
