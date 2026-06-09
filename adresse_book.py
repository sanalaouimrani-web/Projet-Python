from contact import Contact

class AdressBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self, contact: Contact):
        self.contacts.append(contact)
        print("Contact ajouté avec succès !")
        return True
