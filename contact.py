class Contact:
    def __init__(self, nom: str, email: str, num: str):
        self.nom = nom
        self.email = email
        self.num = num

    def __str__(self):
        return f"{self.nom} | {self.email} | {self.num}"
