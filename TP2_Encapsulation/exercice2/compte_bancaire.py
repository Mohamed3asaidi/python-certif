import math
from datetime import datetime, timezone
from uuid import uuid4


def _valider_montant(montant, autoriser_zero=False):
    if isinstance(montant, bool) or not isinstance(montant, (int, float)):
        raise ValueError("Le montant doit être un nombre.")
    if not math.isfinite(montant) or montant < 0 or (montant == 0 and not autoriser_zero):
        raise ValueError("Le montant doit être fini et positif.")


class CompteBancaire:
    def __init__(self, solde_initial: float = 0.0):
        _valider_montant(solde_initial, autoriser_zero=True)
        self.__solde = solde_initial
        self.__identifiant = str(uuid4())
        self.__operations = []

    @property
    def identifiant(self) -> str:
        return self.__identifiant

    def _enregistrer(self, type_operation: str, montant: float):
        self.__operations.append((datetime.now(timezone.utc), type_operation, montant, self.__solde))

    def deposer(self, montant: float):
        _valider_montant(montant)
        self.__solde += montant
        self._enregistrer("Dépôt", montant)

    def retirer(self, montant: float):
        _valider_montant(montant)
        if montant > self.__solde:
            raise ValueError("Fonds insuffisants.")
        self.__solde -= montant
        self._enregistrer("Retrait", montant)

    def get_solde(self) -> float:
        return self.__solde

    def releve_operations(self) -> str:
        lignes = [f"Compte : {self.__identifiant}"]
        for date, operation, montant, solde in self.__operations:
            lignes.append(f"{date.isoformat(timespec='seconds')} | {operation} | "
                          f"{montant:.2f} € | Solde : {solde:.2f} €")
        return "\n".join(lignes)
