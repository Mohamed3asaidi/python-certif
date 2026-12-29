# TP 1 — Classes et objets en Python

Corrigé des dix exercices, compatible avec Python 3.8 et versions ultérieures.

## Ouvrir dans VS Code

Ouvrez le dossier `TP1_POO` avec **Fichier → Ouvrir un dossier**. Sélectionnez un interpréteur Python dans VS Code, puis ouvrez un terminal dans ce dossier.

```powershell
python demo.py
python -m unittest -v
```

Si votre installation utilise le lanceur Windows, remplacez `python` par `py -3`.

## Fichiers

| Exercice | Fichier(s) | Notion |
|---|---|---|
| 1 | `compteur_page.py` | Attribut de classe et d'instance |
| 2 | `article.py` | Calcul et modification du stock |
| 3 | `contact.py`, `carnet.py` | Propriété, liste et recherche |
| 4 | `cercle.py` | Propriété avec validation |
| 5 | `journal.py` | Gestionnaire de contexte |
| 6 | `convertisseur.py` | Méthodes statiques et de classe |
| 7 | `ressource.py` | Cycle de vie et `__del__` |
| 8 | `vecteur.py` | Opérateurs personnalisés |
| 9 | `produit.py` | Dataclass et liste indépendante |
| 10 | `validateurs.py` | Décorateur et rectangle |

`demo.py` présente les dix exercices. `test_tp1.py` vérifie les comportements principaux avec `unittest`. L'exemple du journal utilise un dossier temporaire, supprimé à la fin de la démonstration.

## Précisions sur l'énoncé

- Exercice 1 : le total augmente uniquement lors de l'ajout d'une visite. L'incrément à la création proposé dans l'énoncé donnerait 5 au lieu des 3 annoncés.
- Exercice 8 : Python rend automatiquement le vecteur non hachable après la définition de `__eq__`. C'est adapté à ses coordonnées modifiables.
- Exercice 10 : les indices 1 et 2 valident la largeur et la hauteur dans `__init__`. La méthode `aire` valide son facteur à l'indice 1. Le décorateur accepte aussi les arguments nommés et les valeurs par défaut.
- Exercice 7 : le moment d'appel de `__del__` dépend de Python. Pour libérer une ressource de façon déterministe, utiliser un gestionnaire de contexte comme dans l'exercice 5.
