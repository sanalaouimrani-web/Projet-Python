import json
import os
from contact import Contact

class AdressBook:
    def __init__(self):
        self.contacts = []
        self.load_from_json()

    def add_contact(self, contact: Contact):
        for c in self.contacts:
            if c.nom == contact.nom or c.num == contact.num:
                print("Erreur : Un contact avec ce nom ou ce numéro de téléphone existe déjà.")
                return False
        self.contacts.append(contact)
        self.save_to_json()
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
        if any_deleted:
            self.save_to_json()
        return any_deleted

    def display_contacts(self):
        if not self.contacts:
            print("Le carnet d'adresses est vide.")
        else:
            print("\nListe des contacts :")
            for i, contact in enumerate(sorted(self.contacts, key=lambda x: x.nom.lower()), 1):
                print(f"{i}. {contact}")

    def save_to_json(self):
        data = [{"nom": c.nom, "email": c.email, "num": c.num} for c in self.contacts]
        with open("contacts.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def load_from_json(self):
        if os.path.exists("contacts.json"):
            with open("contacts.json", "r", encoding="utf-8") as f:
                try:
                    data = json.load(f)
                    self.contacts = [Contact(d["nom"], d["email"], d["num"]) for d in data]
                except Exception:
                    self.contacts = []
