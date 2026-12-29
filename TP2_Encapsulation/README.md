# TP 2 — Encapsulation et composition en Python

Deux exercices de programmation orientée objet, compatibles avec Python 3.8 et versions ultérieures.

## Exécution dans VS Code

Ouvrir ce dossier dans VS Code, sélectionner un interpréteur Python, puis lancer dans le terminal.

```powershell
python demo.py
python -m unittest -v
```

Sous Windows, `py -3` peut remplacer `python`.

## Organisation

- `exercice1/compte_bancaire.py` contient le compte avec titulaire interne, solde privé et propriété en lecture seule. Les dépôts et retraits sont validés. L'historique et `CompteEpargne` illustrent les extensions.
- `exercice2/compte_bancaire.py` contient une version indépendante du compte avec `get_solde()`, un identifiant UUID et un relevé horodaté en UTC.
- `exercice2/client.py` associe un client à un compte initial et permet d'ajouter d'autres comptes.
- `demo.py` présente les résultats des deux exercices.
- `test_tp2.py` vérifie les soldes, les validations, la lecture seule, la composition et le relevé.

## Choix de validation

Les opérations invalides lèvent `ValueError`. Le solde ne peut pas être affecté par la propriété `solde`. En Python, le double préfixe `_` applique un renommage interne et ne constitue pas une protection contre un accès volontaire au nom transformé. L'exercice 1 calcule l'intérêt annuel sans le créditer. Les montants utilisent `int` et `float` pour suivre les exemples du TP.
