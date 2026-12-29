import contextlib
import io
import math
import tempfile
import unittest
from pathlib import Path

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


class TestsTP1(unittest.TestCase):
    def test_01_compteur(self):
        CompteurPage.total_visites = 0
        a, b = CompteurPage("Accueil"), CompteurPage("Contact")
        a.ajouter_visite()
        a.ajouter_visite()
        b.ajouter_visite()
        self.assertEqual((a.visites, b.visites, CompteurPage.total_visites), (2, 1, 3))
        self.assertIn("Total global: 3", a.afficher_statistiques())

    def test_02_article(self):
        a = Article("R1", "Clavier", 89.99, 10)
        self.assertAlmostEqual(a.valeur_stock(), 899.9)
        a.ajouter_stock(5)
        self.assertEqual(a.stock, 15)
        with self.assertRaises(ValueError):
            a.ajouter_stock(-1)

    def test_03_carnet(self):
        carnet = Carnet()
        alice = Contact("Alice Dupont", "0612345678", "alice@example.com")
        carnet.ajouter(alice)
        carnet.ajouter(Contact("Bob Martin", "06", "bob@example.com"))
        self.assertEqual(alice.initiale, "A")
        self.assertEqual(Contact("", "", "").initiale, "")
        self.assertEqual(carnet.chercher("ALI"), [alice])
        self.assertEqual(len(carnet), 2)

    def test_04_cercle(self):
        c = Cercle(5)
        self.assertAlmostEqual(c.aire(), 25 * math.pi)
        self.assertAlmostEqual(c.perimetre(), 10 * math.pi)
        with self.assertRaises(ValueError):
            c.rayon = -10
        self.assertEqual(c.rayon, 5)
        with self.assertRaises(ValueError):
            Cercle(0)

    def test_05_journal(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "journal.txt"
            journal = JournalTaches(str(chemin))
            with self.assertRaises(RuntimeError):
                journal.ajouter_tache("Avant")
            with self.assertRaises(ValueError):
                with journal:
                    journal.ajouter_tache("Tâche")
                    raise ValueError("Erreur de test")
            self.assertIsNone(journal.fichier)
            self.assertEqual(chemin.read_text(encoding="utf-8"), "- Tâche\n")

    def test_06_convertisseur(self):
        ancien = Convertisseur.taux_eur_dh
        try:
            Convertisseur.changer_taux(11)
            self.assertEqual(Convertisseur.vers_dh(50), 550)
            self.assertEqual(Convertisseur.depuis_dh(110), 10)
            with self.assertRaises(ValueError):
                Convertisseur.changer_taux(0)
        finally:
            Convertisseur.taux_eur_dh = ancien

    def test_07_ressource(self):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            ressource = Ressource("Données")
            ressource.utiliser()
        self.assertIn("[INIT]", sortie.getvalue())
        self.assertIn("[USE]", sortie.getvalue())

    def test_08_vecteur(self):
        a, b = Vecteur2D(1, 2), Vecteur2D(3, 4)
        self.assertEqual(a + b, Vecteur2D(4, 6))
        self.assertEqual(b - a, Vecteur2D(2, 2))
        self.assertEqual(a * 2, Vecteur2D(2, 4))
        self.assertNotEqual(a, 1)

    def test_09_produit(self):
        a, b = Produit("Thé", 3), Produit("Thé", 3)
        self.assertEqual(a, b)
        a.tags.append("chaud")
        self.assertEqual(b.tags, [])
        self.assertEqual(Produit("Café", 5.5, 10).valeur_totale(), 55)

    def test_10_validation(self):
        r = Rectangle(5, hauteur=10)
        self.assertEqual(r.aire(), 50)
        self.assertEqual(r.aire(facteur=2), 100)
        with self.assertRaises(ValueError):
            Rectangle(0, 10)
        with self.assertRaises(ValueError):
            r.aire(facteur=-1)
        with self.assertRaises(ValueError):
            r.aire(float("nan"))


if __name__ == "__main__":
    unittest.main()
