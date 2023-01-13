# Model/Cellule.py
#

from Model.Constantes import *

#
# Modélisation d'une cellule de la grille d'un démineur
#


def type_cellule(cell: dict) -> bool:
    """
    Détermine si le paramètre est une cellule correcte ou non

    :param cell: objet dont on veut tester le type cellule
    :return: True si c'est une cellule, False sinon
    """
    return type(cell) == dict and const.CONTENU in cell and const.VISIBLE in cell \
        and type(cell[const.VISIBLE] == bool) and type(cell[const.CONTENU]) == int \
        and (0 <= cell[const.CONTENU] <= 8 or cell[const.CONTENU] == const.ID_MINE)

def isContenuCorrect(contenu: int) -> bool:
    """
    Cette fonction vérifie si un contenu est correct pour une cellule.
    Le contenu d’une cellule est un entier compris entre 0 et 8 ou valant const.ID_MINE.
    :param contenu: Le contenu de la cellule (int)
    :return: True si le contenu est valide, False sinon.
    """
    if (type(contenu) == int and contenu >= 0 and contenu <= 8) or contenu == const.ID_MINE :
        return True
    return False

def construireCellule(contenu: int = 0, visible: bool = False) -> dict:
    """
    Cette fonction construit une cellule avec un contenu et une visibilité donnés.
    :param contenu: Le contenu de la cellule (int, 0 par défaut)
    :param visible: La visibilité de la cellule (bool, False par défaut)
    :return: La cellule sous forme de dictionnaire
    """
    if not isContenuCorrect(contenu):
        raise ValueError("construireCellule : le contenu", contenu,"n'est pas correct")
    if type(visible) != bool:
        raise TypeError("construireCellule :  le second paramètre", visible,"n’est pas un booléen")
    return {const.CONTENU : contenu, const.VISIBLE : visible, const.ANNOTATION : None}

def getContenuCellule(cellule: dict) -> int:
    """
    Cette fonction renvoie le contenu de la cellule passée en paramètre.
    :param cellule: La cellule (dict)
    :return: Le contenu de la cellule (int)
    """
    return cellule[const.CONTENU]

def isVisibleCellule(cellule: dict) -> bool:
    """
    Cette fonction vérifie si la cellule passée en paramètre est visible.
    :param cellule: La cellule (dict)
    :return: La visibilité de la cellule (bool)
    """
    return cellule[const.VISIBLE]

def setContenuCellule(cellule: dict, contenu: int) -> None:
    """
    Cette fonction met à jour le contenu d'une cellule: elle modifie le contenu de la cellule (passée en paramètre) avec le contenu passé
    en paramètre.
    :param cellule: La cellule à mettre à jour (dict)
    :param contenu: Le nouveau contenu de la cellule (int)
    :return: None
    """
    if type(contenu) != int:
        raise TypeError("setContenuCellule : Le second paramètre n’est pas un entier.")
    if not type_cellule(cellule):
        raise TypeError("setContenuCellule : Le premier paramètre n’est pas une cellule.")
    if not isContenuCorrect(contenu):
        raise ValueError("setContenuCellule : la valeur du contenu", contenu, "n’est pas correcte.")
    cellule.update({const.CONTENU: contenu})
    return None

def setVisibleCellule(cellule: dict, visible: bool) -> None:
    """
    Cette fonction met à jour la visibilité d'une cellule: elle modifie la visibilité de la cellule passée en paramètre avec la nouvelle visibilité passée en
    paramètre.
    :param cellule: La cellule à mettre à jour (dict)
    :param visible: La nouvelle visibilité de la cellule (bool)
    :return: None
    """
    if type(visible) != bool:
        raise TypeError("setVisibleCellule : Le second paramètre n’est pas un booléen.")
    if not type_cellule(cellule):
        raise TypeError("setVisibleCellule : Le premier paramètre n’est pas une cellule.")
    cellule.update({const.VISIBLE: visible})
    return None

def contientMineCellule(cellule: dict) -> bool:
    """
    Cette fonction vérifie si la cellule passée en paramètre contient une mine.
    :param cellule: La cellule à vérifier (dict)
    :return: True si la cellule contient une mine, False sinon
    """
    if not type_cellule(cellule):
        raise TypeError("contientMineCellule : Le paramètre n’est pas une cellule.")
    if cellule[const.CONTENU] == const.ID_MINE:
        return True
    else:
        return False

def isAnnotationCorrecte(annotation: str) -> bool:
    """
    Cette fonction vérifie si une annotation est correcte pour une cellule: elle retourne un booléen valant True si
    l’annotation est correcte (None, const.DOUTE ou const.FLAG), False sinon.
    :param annotation: L'annotation à vérifier (str)
    :return: True si l'annotation est valide, False sinon.
    """
    if annotation is None or annotation == const.DOUTE or annotation == const.FLAG:
        return True
    return False

def getAnnotationCellule(cellule: dict) -> str:
    """
    Cette fonction renvoie l'annotation de la cellule passée en paramètre.
    :param cellule: La cellule (dict)
    :return: L'annotation de la cellule (str)
    """
    if not type_cellule(cellule):
        raise TypeError("getAnnotationCellule : le paramètre", cellule, "n’est pas une cellule.")
    if const.ANNOTATION not in cellule:
        return None
    return cellule[const.ANNOTATION]

def changeAnnotationCellule(cellule: dict) -> None:
    """
    Cette fonction change l'annotation de la cellule passée en paramètre: elle modifie l’annotation de la cellule
    selon le cycle : None, const.FLAG, const.DOUTE.
    :param cellule: La cellule (dict)
    :return: None
    """
    if not type_cellule(cellule):
        raise TypeError("changeAnnotationCellule : le paramètre", cellule, "n’est pas une cellule.")
    annotation = cellule[const.ANNOTATION]
    if annotation == const.DOUTE:
        cellule[const.ANNOTATION] = None
    elif annotation == None:
        cellule[const.ANNOTATION] = const.FLAG
    elif annotation == const.FLAG:
        cellule[const.ANNOTATION] = const.DOUTE
    return None

def reinitialiserCellule(cellule: dict) -> None:
    """
    Cette fonction réinitialise une cellule: elle réinitialise tous les éléments de la
    cellule pour une nouvelle partie. La cellule ne sera pas visible, contiendra 0 et ne possèdera
    aucune annotation.
    :param cellule: La cellule à réinitialiser (dict)
    :return: None
    """
    cellule[const.CONTENU] = 0
    cellule[const.VISIBLE] = False
    cellule[const.ANNOTATION] = None
    return None










