from exercice1.compte_bancaire import CompteBancaire, CompteEpargne
from exercice2.client import Client


def main():
    print("Exercice 1 — Encapsulation")
    compte = CompteBancaire("Ali", 1000)
    compte.deposer(200)
    compte.retirer(150)
    print(compte)
    print("Solde accessible (lecture) :", compte.solde)
    try:
        compte.solde = 500
    except AttributeError as erreur:
        print("Modification refusée :", erreur)
    print("Historique :", compte.operations)
    epargne = CompteEpargne("Ali", 1000, 2)
    print("Intérêt annuel :", epargne.calculer_interet(), "€")

    print("\nExercice 2 — Composition")
    client = Client("Yassir")
    client.compte.deposer(300)
    client.compte.retirer(50)
    client.afficher()
    client.ajouter_compte(100)
    print(client.compte.releve_operations())


if __name__ == "__main__":
    main()
