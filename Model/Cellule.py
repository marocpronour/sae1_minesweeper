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

def isContenuCorrect(contenu: int):
    if (type(contenu) == int and contenu >= 0 and contenu <= 8) or contenu == const.ID_MINE :
        return True
    return False

def construireCellule(contenu: int = 0, visible: bool = False) -> dict:
    if not isContenuCorrect(contenu):
        raise ValueError("construireCellule : le contenu", contenu,"n'est pas correct")
    if type(visible) != bool:
        raise TypeError("construireCellule :  le second paramètre", visible,"n’est pas un booléen")
    return {const.CONTENU : contenu, const.VISIBLE : visible, const.ANNOTATION : None}

def getContenuCellule(cellule: dict):
    return cellule[const.CONTENU]

def isVisibleCellule(cellule: dict):
    return cellule[const.VISIBLE]

def setContenuCellule(cellule: dict, contenu: int) -> None:
    if type(contenu) != int:
        raise TypeError("setContenuCellule : Le second paramètre n’est pas un entier.")
    if type_cellule(cellule) == False:
        raise TypeError("setContenuCellule : Le premier paramètre n’est pas une cellule.")
    if isContenuCorrect(contenu) == False:
        raise ValueError("setContenuCellule : la valeur du contenu", contenu, "n’est pas correcte.")
    cellule.update({const.CONTENU: contenu})
    return None

def setVisibleCellule(cellule: dict, visible: bool) -> None:
    if type(visible) != bool:
        raise TypeError("setVisibleCellule : Le second paramètre n’est pas un booléen.")
    if type_cellule(cellule) == False:
        raise TypeError("setVisibleCellule : Le premier paramètre n’est pas une cellule.")
    cellule.update({const.VISIBLE: visible})
    return None

def contientMineCellule(cellule: dict) -> bool:
    if type_cellule(cellule) == False:
        raise TypeError("contientMineCellule : Le paramètre n’est pas une cellule.")
    if cellule[const.CONTENU] == const.ID_MINE:
        return True
    else:
        return False

def isAnnotationCorrecte(annotation: str) -> bool:
    if annotation is None or annotation == const.DOUTE or annotation == const.FLAG:
        return True
    return False

def getAnnotationCellule(cellule: dict) -> str:
    if not type_cellule(cellule):
        raise TypeError("getAnnotationCellule : le paramètre", cellule, "n’est pas une cellule.")
    if const.ANNOTATION not in cellule:
        return None
    return cellule[const.ANNOTATION]

def changeAnnotationCellule(cellule: dict) -> None:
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
    cellule[const.CONTENU] = 0
    cellule[const.VISIBLE] = False
    cellule[const.ANNOTATION] = None
    return None










