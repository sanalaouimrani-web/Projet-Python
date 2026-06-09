import re
from contact import Contact
from adresse_book import AdressBook

def main():
    book = AdressBook()

    regex_nom = r"^[a-zA-Z\s]+$"
    regex_email = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    regex_num = r"^(06|07)\d{8}$"

    while True:
        print("\nMenu :")
        print("  1. Add Contact")
        print("  2. Remove Contact")
        print("  3. Display Contacts")
        print("  5. Quit")
        
        choice = input("\nVotre choix : ").strip()
        if choice == "1":
            nom = input("Nom       : ").strip()
            if re.fullmatch(regex_nom, nom) is None:
                print("Erreur : Le nom doit être composé de lettres et d'espaces.")
                continue
            email = input("Email     : ").strip()
            if re.fullmatch(regex_email, email) is None:
                print("Erreur : L'email doit être valide.")
                continue
            num = input("Téléphone : ").strip()
            if re.fullmatch(regex_num, num) is None:
                print("Erreur : Le numéro doit faire 10 chiffres (06/07...).")
                continue
            try:
                book.add_contact(Contact(nom, email, num))
            except AssertionError as err:
                print(f"Erreur : {err}")
        elif choice == "2":
            nom = input("Nom du contact à supprimer : ").strip()
            book.remove_contact(nom)
        elif choice == "3":
            book.display_contacts()
        elif choice == "5":
            confirm = input("Êtes-vous sûr de vouloir quitter ? (o/n) : ").strip().lower()
            if confirm == 'o':
                print("👋 Au revoir !")
                break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    main()
