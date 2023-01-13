# Coordonnee.py

import const

# Définition des coordonnées (ligne, colonne)


def type_coordonnee(coord: tuple) -> bool:
    """
    Détermine si le paramètre correspond ou non à une coordonnée.

    Cette fonction teste notamment si les lignes et colonnes sont bien positives. Dans le cas contraire, la fonction
    retourne `False`.

    :param coord: couple représentant le numéro de ligne et celui de la colonne (commençant les deux à 0)
    :return: `True` si le paramètre correspond à une coordonnée, `False` sinon.
    """
    return type(coord) == tuple and len(coord) == 2 and type(coord[0]) == int and type(coord[1]) == int \
        and coord[0] >= 0 and coord[1] >= 0

def construireCoordonnee(li: int, co: int) -> tuple:
    """
    Cette fonction construit une coordonnée à partir de deux entiers li (numéro de ligne) et co (numéro de colonne).

    :param li: le numéro de ligne (int)
    :param co: le numéro de colonne (int)
    :return (li, co): La coordonnée sous forme de tuple (li, co)
    """
    if type(li) != int or type(co) != int:
        raise TypeError("construireCoordonnee : Le numéro de ligne", li, "ou le numéro de colonne", co, "ne sont pas des entiers")
    if li < 0 or co < 0:
        raise ValueError("construireCoordonnee : Le numéro de ligne", li, "ou le numéro de colonne", co, "ne sont pas positifs")
    return (li, co)

def getLigneCoordonnee(coordonnee: tuple) -> int:
    """
    Cette fonction renvoie le numéro de ligne d'une coordonnée.

    :param coordonnee: la coordonnée (tuple)
    :return: Le numéro de ligne de la coordonnée (int)
    """
    if not type_coordonnee(coordonnee):
        raise TypeError("getLigneCoordonnee : Le paramètre n’est pas une coordonnée")
    return coordonnee[0]

def getColonneCoordonnee(coordonnee: tuple) -> int:
    """
    Cette fonction renvoie le numéro de colonne d'une coordonnée.

    :param coordonnee: la coordonnée (tuple)
    :return: Le numéro de colonne de la coordonnée (int)
    """
    if not type_coordonnee(coordonnee):
        raise TypeError("getColonneCoordonnee : Le paramètre n’est pas une coordonnée")
    return coordonnee[1]

