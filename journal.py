class JournalTaches:
    def __init__(self, nom_fichier: str = "journal.txt"):
        self.nom_fichier = nom_fichier
        self.fichier = None

    def __enter__(self):
        if self.fichier is not None:
            raise RuntimeError("Le journal est déjà ouvert.")
        self.fichier = open(self.nom_fichier, "a", encoding="utf-8")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.fichier is not None:
            try:
                self.fichier.close()
            finally:
                self.fichier = None
        return False

    def ajouter_tache(self, description: str):
        if self.fichier is None:
            raise RuntimeError("Le journal n'est pas ouvert. Utilisez 'with'.")
        self.fichier.write(f"- {description}\n")
