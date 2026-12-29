import unittest
from contextlib import redirect_stdout
from io import StringIO

from exercice1.compte_bancaire import CompteBancaire, CompteEpargne
from exercice2.client import Client


class TestEncapsulation(unittest.TestCase):
    def test_solde_et_operations(self):
        compte = CompteBancaire("Ali", 1000)
        compte.deposer(200)
        compte.retirer(150)
        self.assertEqual(compte.solde, 1050)
        self.assertEqual(len(compte.operations), 2)
        self.assertEqual(str(compte), "Titulaire : Ali, Solde : 1050 €")

    def test_solde_lecture_seule(self):
        compte = CompteBancaire("Ali", 100)
        with self.assertRaises(AttributeError):
            compte.solde = 500
        self.assertEqual(compte.solde, 100)

    def test_montants_invalides(self):
        with self.assertRaises(ValueError):
            CompteBancaire("Ali", -1)
        compte = CompteBancaire("Ali", 100)
        for montant in (0, -1, float("nan"), float("inf"), "10", True):
            with self.subTest(montant=montant):
                with self.assertRaises(ValueError):
                    compte.deposer(montant)
                with self.assertRaises(ValueError):
                    compte.retirer(montant)
        with self.assertRaises(ValueError):
            compte.retirer(101)
        self.assertEqual(compte.solde, 100)
        self.assertEqual(compte.operations, ())

    def test_epargne(self):
        compte = CompteEpargne("Ali", 1000, 2)
        self.assertEqual(compte.calculer_interet(), 20)
        self.assertEqual(compte.solde, 1000)


class TestComposition(unittest.TestCase):
    def test_client(self):
        client = Client("Yassir")
        client.compte.deposer(300)
        client.compte.retirer(50)
        sortie = StringIO()
        with redirect_stdout(sortie):
            client.afficher()
        self.assertEqual(sortie.getvalue().strip(), "Client : Yassir, Solde : 250.0€")

    def test_comptes_independants(self):
        client = Client("Yassir")
        autre = client.ajouter_compte(100)
        self.assertNotEqual(client.compte.identifiant, autre.identifiant)
        self.assertEqual(len(client.comptes), 2)
        self.assertEqual(client.compte.get_solde(), 0)
        self.assertEqual(autre.get_solde(), 100)

    def test_releve(self):
        compte = Client("Yassir").compte
        compte.deposer(300)
        compte.retirer(50)
        releve = compte.releve_operations()
        self.assertIn(compte.identifiant, releve)
        self.assertIn("+00:00", releve)
        self.assertIn("Dépôt", releve)
        self.assertIn("Retrait", releve)
        self.assertIn("250.00 €", releve)

    def test_retrait_refuse(self):
        compte = Client("Yassir").compte
        with self.assertRaises(ValueError):
            compte.retirer(10)
        self.assertEqual(compte.get_solde(), 0)
        self.assertNotIn("Retrait", compte.releve_operations())


if __name__ == "__main__":
    unittest.main()
