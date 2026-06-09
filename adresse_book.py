from contact import Contact

class AdressBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self, contact: Contact):
        for c in self.contacts:
            if c.nom == contact.nom or c.num == contact.num:
                print("Erreur : Un contact avec ce nom ou ce numéro de téléphone existe déjà.")
                return False
        self.contacts.append(contact)
        print("Contact ajouté avec succès !")
        return True

    def remove_contact(self, val_str: str):
        noms = [n.strip() for n in val_str.split(",")]
        any_deleted = False
        for nom in noms:
            for c in self.contacts:
                if c.nom == nom:
                    self.contacts.remove(c)
                    print(f"Contact '{nom}' supprimé avec succès !")
                    any_deleted = True
                    break
            else:
                print(f"Contact '{nom}' introuvable !")
        return any_deleted

    def display_contacts(self):
        if not self.contacts:
            print("Le carnet d'adresses est vide.")
        else:
            print("\nListe des contacts (triée par ordre alphabétique) :")
            for i, contact in enumerate(sorted(self.contacts, key=lambda x: x.nom.lower()), 1):
                print(f"{i}. {contact}")
