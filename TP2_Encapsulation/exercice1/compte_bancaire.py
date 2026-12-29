import math


def _montant_valide(montant, autoriser_zero=False):
    if isinstance(montant, bool) or not isinstance(montant, (int, float)):
        raise ValueError("Le montant doit être un nombre.")
    if not math.isfinite(montant) or montant < 0 or (montant == 0 and not autoriser_zero):
        raise ValueError("Le montant doit être fini et positif.")


class CompteBancaire:
    def __init__(self, titulaire: str, solde_initial: float = 0):
        _montant_valide(solde_initial, autoriser_zero=True)
        self._titulaire = titulaire
        self.__solde = solde_initial
        self._operations = []

    def deposer(self, montant: float):
        _montant_valide(montant)
        self.__solde += montant
        self._operations.append(("Dépôt", montant))

    def retirer(self, montant: float):
        _montant_valide(montant)
        if montant > self.__solde:
            raise ValueError("Fonds insuffisants.")
        self.__solde -= montant
        self._operations.append(("Retrait", montant))

    @property
    def solde(self) -> float:
        return self.__solde

    @property
    def operations(self) -> tuple:
        return tuple(self._operations)

    def __str__(self) -> str:
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"


class CompteEpargne(CompteBancaire):
    """Extension pédagogique avec un taux annuel exprimé en pourcentage."""
    def __init__(self, titulaire: str, solde_initial: float = 0, taux_annuel: float = 2):
        _montant_valide(taux_annuel, autoriser_zero=True)
        super().__init__(titulaire, solde_initial)
        self.taux_annuel = taux_annuel

    def calculer_interet(self) -> float:
        """Calcule l'intérêt annuel sans le verser sur le compte."""
        return self.solde * self.taux_annuel / 100
