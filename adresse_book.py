import sqlite3
import csv
from contact import Contact
from database import get_connection

class AdressBook:
    def __init__(self):
        self.contacts = []
        self.load_contacts()

    def add_contact(self, contact: Contact):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO contacts (nom, email, num) VALUES (?, ?, ?)",
                (contact.nom, contact.email, contact.num)
            )
            conn.commit()
            success = True
        except sqlite3.IntegrityError:
            success = False
        finally:
            conn.close()
        if success:
            self.load_contacts()
        return success

    def remove_contact(self, nom: str):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM contacts WHERE nom = ?", (nom,))
        conn.commit()
        success = cursor.rowcount > 0
        conn.close()
        if success:
            self.load_contacts()
        return success

    def load_contacts(self):
        self.contacts = []
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT nom, email, num FROM contacts")
        rows = cursor.fetchall()
        for r in rows:
            self.contacts.append(Contact(r[0], r[1], r[2]))
        conn.close()

    def display_contacts(self):
        self.load_contacts()
        if not self.contacts:
            print("Le carnet d'adresses est vide.")
        else:
            print("\nListe des contacts :")
            for i, contact in enumerate(sorted(self.contacts, key=lambda x: x.nom.lower()), 1):
                print(f"{i}. {contact}")

    def export_to_csv(self, filename="contacts.csv"):
        self.load_contacts()
        try:
            with open(filename, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(["Nom", "Email", "Téléphone"])
                for c in self.contacts:
                    writer.writerow([c.nom, c.email, c.num])
            return True
        except Exception:
            return False
