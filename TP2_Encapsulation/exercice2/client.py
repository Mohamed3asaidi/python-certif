from .compte_bancaire import CompteBancaire


class Client:
    def __init__(self, nom: str):
        self.nom = nom
        self.compte = CompteBancaire()
        self._comptes = [self.compte]

    def ajouter_compte(self, solde_initial: float = 0.0) -> CompteBancaire:
        compte = CompteBancaire(solde_initial)
        self._comptes.append(compte)
        return compte

    @property
    def comptes(self) -> tuple:
        return tuple(self._comptes)

    def afficher(self):
        print(f"Client : {self.nom}, Solde : {self.compte.get_solde()}€")
