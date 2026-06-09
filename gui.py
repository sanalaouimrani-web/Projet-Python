import tkinter as tk
from tkinter import messagebox
from adresse_book import AdressBook
from contact import Contact

class Contact_GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Carnet d'Adresses")
        self.root.geometry("480x450")
        
        self.book = AdressBook()
        
        mainframe = tk.Frame(root, padx=10, pady=10)
        mainframe.pack(fill=tk.BOTH, expand=True)
        
        frameH = tk.Frame(mainframe, bd=2, relief=tk.GROOVE, padx=10, pady=10)
        frameH.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(frameH, text="Nom :").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.nom_var = tk.StringVar()
        self.nom_entry = tk.Entry(frameH, textvariable=self.nom_var)
        self.nom_entry.grid(row=0, column=1, pady=5)
        
        tk.Label(frameH, text="Email :").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.email_var = tk.StringVar()
        self.email_entry = tk.Entry(frameH, textvariable=self.email_var)
        self.email_entry.grid(row=1, column=1, pady=5)

        tk.Label(frameH, text="Tel :").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.tel_var = tk.StringVar()
        self.tel_entry = tk.Entry(frameH, textvariable=self.tel_var)
        self.tel_entry.grid(row=2, column=1, pady=5)
        
        self.btn_effacer = tk.Button(frameH, text="Effacer", command=self.clear_fields)
        self.btn_effacer.grid(row=3, column=0, columnspan=2, pady=5)
        
        frameM = tk.Frame(mainframe, bd=2, relief=tk.GROOVE)
        frameM.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.listbox = tk.Listbox(frameM)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(frameM, command=self.listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox.config(yscrollcommand=scrollbar.set)
        
        frameB = tk.Frame(mainframe, bd=2, relief=tk.GROOVE, padx=5, pady=5)
        frameB.pack(fill=tk.X)
        
        self.btn_ajouter = tk.Button(frameB, text="Ajouter", command=self.add_contact)
        self.btn_ajouter.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)
        
        self.btn_supprimer = tk.Button(frameB, text="Supprimer", command=self.delete_contact)
        self.btn_supprimer.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)
        
        self.btn_afficher = tk.Button(frameB, text="Afficher", command=self.refresh_list)
        self.btn_afficher.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)
        
        self.btn_exporter = tk.Button(frameB, text="Exporter CSV", command=self.export_csv, bg="#FF9800", fg="white")
        self.btn_exporter.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)
        
        self.refresh_list()

    def clear_fields(self):
        self.nom_var.set("")
        self.email_var.set("")
        self.tel_var.set("")

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        for c in sorted(self.book.contacts, key=lambda x: x.nom.lower()):
            self.listbox.insert(tk.END, c.nom)

    def add_contact(self):
        nom = self.nom_var.get().strip()
        email = self.email_var.get().strip()
        tel = self.tel_var.get().strip()
        
        try:
            contact = Contact(nom, email, tel)
            if self.book.add_contact(contact):
                self.refresh_list()
                self.clear_fields()
            else:
                messagebox.showerror("Erreur", "Le contact existe déjà.")
        except AssertionError as e:
            messagebox.showerror("Erreur", str(e))

    def delete_contact(self):
        selection = self.listbox.curselection()
        if selection:
            nom = self.listbox.get(selection[0])
            if messagebox.askyesno("Confirmation", f"Voulez-vous supprimer {nom} ?"):
                self.book.remove_contact(nom)
                self.refresh_list()
                self.clear_fields()
        else:
            messagebox.showwarning("Attention", "Veuillez sélectionner un contact.")

    def export_csv(self):
        if self.book.export_to_csv():
            messagebox.showinfo("Succès", "Contacts exportés avec succès dans 'contacts.csv' !")
        else:
            messagebox.showerror("Erreur", "Échec de l'exportation.")

def start_gui():
    root = tk.Tk()
    app = Contact_GUI(root)
    root.mainloop()

if __name__ == "__main__":
    from auth_gui import show_login
    show_login(start_gui)
