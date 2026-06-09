from contact import Contact
from adresse_book import AdressBook

def main():
    book = AdressBook()
    while True:
        print("\nMenu :")
        print("  1. Add Contact")
        print("  2. Remove Contact")
        print("  3. Display Contacts")
        print("  5. Quit")
        
        choice = input("\nVotre choix : ").strip()
        if choice == "1":
            nom = input("Nom       : ").strip()
            email = input("Email     : ").strip()
            num = input("Téléphone : ").strip()
            book.add_contact(Contact(nom, email, num))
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
