from contact import Contact


class Carnet:
    def __init__(self):
        self.contacts = []

    def ajouter(self, contact: Contact):
        self.contacts.append(contact)

    def chercher(self, nom_partiel: str) -> list:
        recherche = nom_partiel.lower()
        return [c for c in self.contacts if recherche in c.nom.lower()]

    def __len__(self) -> int:
        return len(self.contacts)
