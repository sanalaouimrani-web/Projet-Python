import tkinter as tk
from tkinter import messagebox
from auth import Authenticator

class LoginWindow:
    def __init__(self, root, on_success):
        self.root = root
        self.root.title("Connexion Administrateur")
        self.root.geometry("300x180")
        self.on_success = on_success
        self.auth = Authenticator()
        
        frame = tk.Frame(self.root, padx=20, pady=20)
        frame.pack(expand=True, fill=tk.BOTH)
        
        tk.Label(frame, text="Utilisateur :").pack(anchor=tk.W)
        self.user_entry = tk.Entry(frame)
        self.user_entry.pack(fill=tk.X, pady=5)
        
        tk.Label(frame, text="Mot de passe :").pack(anchor=tk.W)
        self.pass_entry = tk.Entry(frame, show="*")
        self.pass_entry.pack(fill=tk.X, pady=5)
        
        self.btn = tk.Button(frame, text="Se connecter", command=self.login)
        self.btn.pack(fill=tk.X, pady=10)
        
    def login(self):
        u = self.user_entry.get().strip()
        p = self.pass_entry.get()
        if self.auth.verify_credentials(u, p):
            self.root.destroy()
            self.on_success()
        else:
            messagebox.showerror("Erreur", "Identifiants invalides.")

def show_login(on_success):
    root = tk.Tk()
    app = LoginWindow(root, on_success)
    root.mainloop()
