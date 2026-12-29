import functools
import inspect
import math


def valider_positif(*indices: int):
    """Valide les arguments numériques strictement positifs aux indices donnés."""
    def decorator(func):
        signature = inspect.signature(func)
        noms = list(signature.parameters)
        if any(idx < 0 or idx >= len(noms) for idx in indices):
            raise ValueError("Indice d'argument invalide.")

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            arguments = signature.bind(*args, **kwargs)
            arguments.apply_defaults()
            for idx in indices:
                value = arguments.arguments[noms[idx]]
                if (isinstance(value, bool) or not isinstance(value, (int, float))
                        or not value > 0 or (isinstance(value, float) and not math.isfinite(value))):
                    raise ValueError(f"L'argument à l'index {idx} doit être un nombre positif.")
            return func(*args, **kwargs)
        return wrapper
    return decorator


class Rectangle:
    @valider_positif(1, 2)
    def __init__(self, largeur: float, hauteur: float):
        self.largeur = largeur
        self.hauteur = hauteur

    @valider_positif(1)
    def aire(self, facteur: float = 1.0) -> float:
        return self.largeur * self.hauteur * facteur
