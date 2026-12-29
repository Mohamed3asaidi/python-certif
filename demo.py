"""Exemples des dix exercices. Lancer avec python demo.py."""
import gc
from pathlib import Path
from tempfile import TemporaryDirectory

from article import Article
from carnet import Carnet
from cercle import Cercle
from compteur_page import CompteurPage
from contact import Contact
from convertisseur import Convertisseur
from journal import JournalTaches
from produit import Produit
from ressource import Ressource
from validateurs import Rectangle
from vecteur import Vecteur2D


def main():
    print("\n1 — Compteur de visites")
    accueil = CompteurPage("Accueil")
    contact = CompteurPage("Contact")
    accueil.ajouter_visite()
    accueil.ajouter_visite()
    contact.ajouter_visite()
    print(accueil.afficher_statistiques())
    print(contact.afficher_statistiques())

    print("\n2 — Article")
    article = Article("REF-001", "Clavier mécanique", 89.99, 10)
    print(article.valeur_stock())
    article.ajouter_stock(5)
    print(article)

    print("\n3 — Carnet")
    carnet = Carnet()
    alice = Contact("Alice Dupont", "0612345678", "alice@example.com")
    carnet.ajouter(alice)
    carnet.ajouter(Contact("Bob Martin", "0698765432", "bob@example.com"))
    print(alice.initiale, carnet.chercher("ali"), len(carnet))

    print("\n4 — Cercle")
    cercle = Cercle(5.0)
    print("Aire :", cercle.aire(), "Périmètre :", cercle.perimetre())
    try:
        cercle.rayon = -10
    except ValueError as erreur:
        print(erreur)

    print("\n5 — Journal")
    # Un dossier temporaire évite d'accumuler des tâches à chaque démonstration.
    with TemporaryDirectory() as dossier:
        chemin = Path(dossier) / "taches_demo.txt"
        with JournalTaches(str(chemin)) as journal:
            journal.ajouter_tache("Réviser la POO")
            journal.ajouter_tache("Faire le TP 1")
        print(chemin.read_text(encoding="utf-8"), end="")

    print("\n6 — Convertisseur")
    print(Convertisseur.vers_dh(100))
    Convertisseur.changer_taux(11.0)
    print(Convertisseur.depuis_dh(110), Convertisseur().vers_dh(50))

    print("\n7 — Cycle de vie")
    ressource = Ressource("Fichier de données")
    ressource.utiliser()
    del ressource
    gc.collect()

    print("\n8 — Vecteurs")
    v1, v2 = Vecteur2D(1, 2), Vecteur2D(3, 4)
    print(v1 + v2, v2 - v1, v1 * 2, v1 == Vecteur2D(1, 2))

    print("\n9 — Produits")
    p1 = Produit("Café", 5.5, 10, ["boisson", "chaud"])
    p2 = Produit("Café", 5.5, 10, ["boisson", "chaud"])
    print(p1, p1 == p2, p1.valeur_totale(), Produit("Thé", 3.0).tags)

    print("\n10 — Validation")
    rectangle = Rectangle(5, 10)
    print(rectangle.aire())
    try:
        rectangle.aire(-1)
    except ValueError as erreur:
        print(erreur)


if __name__ == "__main__":
    main()
