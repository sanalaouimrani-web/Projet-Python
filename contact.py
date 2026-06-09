import re

class Contact:
    def __init__(self, nom: str, email: str, num: str):
        nom = nom.strip()
        email = email.strip()
        num = num.strip()

        regex_nom = r"^[a-zA-Z\s]+$"
        regex_email = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
        regex_num = r"^(06|07)\d{8}$"

        assert re.fullmatch(regex_nom, nom) is not None, \
            "Le nom doit être une chaîne non vide composée de lettres et d'espaces."
        assert re.fullmatch(regex_email, email) is not None, \
            "L'email doit être une adresse email valide."
        assert re.fullmatch(regex_num, num) is not None, \
            "Le numéro de téléphone doit être 10 chiffres commençant par 06 ou 07."

        self.nom = nom
        self.email = email
        self.num = num

    def __str__(self):
        return f"{self.nom} | {self.email} | {self.num}"
