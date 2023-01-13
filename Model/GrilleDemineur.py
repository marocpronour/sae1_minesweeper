# GrilleDemineur.py

from Model.Cellule import *
from Model.Coordonnee import *
from random import shuffle, randint
from itertools import filterfalse


# Méthode gérant la grille du démineur
# La grille d'un démineur est un tableau 2D régulier (rectangulaire)
#
# Il s'agira d'une liste de liste


def type_grille_demineur(grille: list) -> bool:
    """
    Détermine si le paramètre représente une grille d'un démineur.

    :param grille: objet à tester
    :return: `True` s'il peut s'agit d'une grille de démineur, `False` sinon
    """
    if type(grille) != list:
        return False
    # Récupération du nombre de lignes
    nl = len(grille)
    # Il faut que la grille comporte au moins une ligne
    if nl == 0:
        return False
    nc = len(grille[0])
    if nc == 0:
        return False
    return next(filterfalse(lambda line: type(line) == list and len(line) == nc
                            and next(filterfalse(type_cellule, line), True) is True, grille), True) is True
    # Tableau régulier
    # nc = None
    # for line in grille:
    #     if type(line) != list:
    #         return False
    #     if nc is None:
    #         nc = len(line)
    #         # Il faut que la grille comporte au moins une colonne
    #         if nc == 0:
    #             return False
    #     elif nc != len(line):
    #         return False
    #     # Test des cellules de la ligne
    #     if not next(filterfalse(type_cellule, line), True):
    #         return False
    # for cell in line:
    #     if not type_cellule(cell):
    #         return False
    # return True

def construireGrilleDemineur(nbLignes: int, nbColonnes: int) -> list:
        if nbLignes <= 0 or nbColonnes <= 0:
            raise ValueError("construireGrilleDemineur : Le nombre de lignes", nbLignes, "ou de colonnes", nbColonnes,"est négatif ou nul.")
        if type(nbLignes) != int or type(nbColonnes) != int:
            raise TypeError("construireGrilleDemineur : Le nombre de lignes", nbLignes, "ou de colonnes", nbColonnes, "n’est pas un entier.")
        grille = []
        for i in range(nbLignes):
            Temp = []
            for j in range(nbColonnes):
                Temp = Temp + [construireCellule()]

            grille = grille + [Temp]

        return grille

def getNbLignesGrilleDemineur(grille: list):
    if type_grille_demineur(grille) == False:
        raise TypeError("getNbLignesGrilleDemineur : Le paramètre n’est pas une grille")
    return len(grille)

def getNbColonnesGrilleDemineur(grille: list):
    if type_grille_demineur(grille) == False:
        raise TypeError("getNbColonnesGrilleDemineur : Le paramètre n’est pas une grille")
    return len(grille[0])

def isCoordonneeCorrecte(grille: list, coordonnee: tuple) -> bool:
    if type_grille_demineur(grille) == False or type_coordonnee(coordonnee) == False:
        raise TypeError("isCoordonneeCorrecte : un des paramètres n’est pas du bon type.")
    if getLigneCoordonnee(coordonnee) < getNbLignesGrilleDemineur(grille) and getColonneCoordonnee(coordonnee) < getNbColonnesGrilleDemineur(grille):
        return True
    return False

def getCelluleGrilleDemineur(grille: list, coordonnee: tuple):
    if type_grille_demineur(grille) == False or type_coordonnee(coordonnee) == False:
        raise TypeError("getCelluleGrilleDemineur : un des paramètres n’est pas du bon type.")
    if isCoordonneeCorrecte(grille, coordonnee) == False:
        raise IndexError("getCelluleGrilleDemineur : coordonnée non contenue dans la grille.")
    return grille[coordonnee[0]][coordonnee[1]]

def getContenuGrilleDemineur(grille: list, coordonnee: tuple):
    return getContenuCellule(getCelluleGrilleDemineur(grille, coordonnee))

def setContenuGrilleDemineur(grille: list, coordonnee: tuple, contenu: int):
    return setContenuCellule(getCelluleGrilleDemineur(grille, coordonnee), contenu)

def isVisibleGrilleDemineur(grille: list, coordonnee: tuple):
    return isVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee))

def setVisibleGrilleDemineur(grille: list, coordonnee: tuple, visible: bool):
    return setVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee), visible)

def contientMineGrilleDemineur(grille: list, coordonnee: tuple):
    return contientMineCellule(getCelluleGrilleDemineur(grille, coordonnee))

def getCoordonneeVoisinsGrilleDemineur(grille: list, coordonnee: tuple) -> list:
    if type_grille_demineur(grille) == False or type_coordonnee(coordonnee) == False:
        raise TypeError("getCoordonneeVoisinsGrilleDemineur : un des paramètres n’est pas du bon type.")
    if isCoordonneeCorrecte(grille, coordonnee) == False:
        raise IndexError("getCoordonneeVoisinsGrilleDemineur : la coordonnée n’est pas dans la grille.")
    voisins = []
    for i in range(max(getLigneCoordonnee(coordonnee) - 1, 0), min(getLigneCoordonnee(coordonnee) + 1, len(grille) - 1) + 1):
        for j in range(max(getColonneCoordonnee(coordonnee) - 1, 0), min(getColonneCoordonnee(coordonnee) + 1, len(grille[0]) - 1) + 1):
            if (i, j) != coordonnee and isCoordonneeCorrecte(grille, (i, j)):
                voisins.append((i, j))
    return voisins

def placerMinesGrilleDemineur(grille: list, nb: int, coordonnee: tuple) -> None:
    if nb < 0 or nb > (len(grille)*len(grille[0])-1):
        raise ValueError("placerMinesGrilleDemineur : Nombre de bombes à placer incorrect.")
    if not isCoordonneeCorrecte(grille, coordonnee):
        raise IndexError("placerMinesGrilleDemineur : la coordonnée n'est pas dans le grille.")
    lstMinePlacer = []
    mine_placees = 0
    while mine_placees < nb:
        coordonnee_cell = (randint(0, len(grille) - 1), randint(0, len(grille[0]) - 1))
        if coordonnee_cell != coordonnee and not coordonnee_cell in lstMinePlacer:
            setContenuCellule(grille[getLigneCoordonnee(coordonnee_cell)][getColonneCoordonnee(coordonnee_cell)], const.ID_MINE)
            lstMinePlacer.append(coordonnee_cell)
            mine_placees += 1
    compterMinesVoisinesGrilleDemineur(grille)
    return None

def compterMinesVoisinesGrilleDemineur(grille: list) -> None:
    for ligne in range(getNbLignesGrilleDemineur(grille)):
        for colonne in range(getNbColonnesGrilleDemineur(grille)):
            if not contientMineGrilleDemineur(grille, (ligne, colonne)):
                voisins = getCoordonneeVoisinsGrilleDemineur(grille, (ligne, colonne))
                nb_mines = 0
                for coordonnee in voisins:
                    if contientMineGrilleDemineur(grille, coordonnee):
                        nb_mines += 1
                        setContenuGrilleDemineur(grille, (ligne, colonne), nb_mines)
    return None

def getNbMinesGrilleDemineur(grille: list) -> int:
    if not type_grille_demineur(grille):
        raise ValueError("getNbMinesGrilleDemineur : le paramètre n’est pas une grille.")
    nb_mines = 0
    for ligne in range(getNbLignesGrilleDemineur(grille)):
        for colonne in range(getNbColonnesGrilleDemineur(grille)):
            if contientMineGrilleDemineur(grille, (ligne, colonne)):
                nb_mines += 1
    return nb_mines

def getAnnotationGrilleDemineur(grille: list, coordonnee: tuple) -> str:
    return getAnnotationCellule(getCelluleGrilleDemineur(grille, coordonnee))

def getMinesRestantesGrilleDemineur(grille: list) -> int:
    nb_mines = 0
    nb_flags = 0
    for i in range(getNbLignesGrilleDemineur(grille)):
        for j in range(getNbColonnesGrilleDemineur(grille)):
            coordonnee = (i, j)
            if contientMineCellule(getCelluleGrilleDemineur(grille, coordonnee)):
                nb_mines += 1
            if getAnnotationCellule(getCelluleGrilleDemineur(grille, coordonnee)) == const.FLAG:
                nb_flags += 1
    return (nb_mines - nb_flags)

def gagneGrilleDemineur(grille: list) -> bool:
    for i in range(getNbLignesGrilleDemineur(grille)):
        for j in range(getNbColonnesGrilleDemineur(grille)):
            coordonnee = (i, j)
            if (not contientMineCellule(getCelluleGrilleDemineur(grille, coordonnee)) and not isVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee))) or (getContenuCellule(getCelluleGrilleDemineur(grille, coordonnee)) == const.ID_MINE and getAnnotationCellule(getCelluleGrilleDemineur(grille, coordonnee)) == const.FLAG and isVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee))):
                return False
    return True

def perduGrilleDemineur(grille: list) -> bool:
    for i in range(getNbLignesGrilleDemineur(grille)):
        for j in range(getNbColonnesGrilleDemineur(grille)):
            coordonnee = (i, j)
            if (contientMineCellule(getCelluleGrilleDemineur(grille, coordonnee)) and isVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee))):
                return True
    return False

def reinitialiserGrilleDemineur(grille: list) -> None:
    for i in range(getNbLignesGrilleDemineur(grille)):
        for j in range(getNbColonnesGrilleDemineur(grille)):
            coordonnee = (i, j)
            reinitialiserCellule(getCelluleGrilleDemineur(grille, coordonnee))
    return None

def decouvrirGrilleDemineur(grille: list, coordonnee: tuple) -> set:
    set_coordonnee = set()
    if not isVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee)):
        setVisibleGrilleDemineur(grille, coordonnee, True)
        set_coordonnee.add(coordonnee)
    if getContenuGrilleDemineur(grille, coordonnee) == 0:
        for voisin in getCoordonneeVoisinsGrilleDemineur(grille, coordonnee):
            if not isVisibleGrilleDemineur(grille, voisin):
                set_coordonnee.update(decouvrirGrilleDemineur(grille, voisin))
    return set_coordonnee

def simplifierGrilleDemineur(grille: list, coordonnee: tuple) -> set:
    set_coordonnee = set()
    nb_flags = 0
    if isVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee)):
        for voisin in getCoordonneeVoisinsGrilleDemineur(grille, coordonnee):
            if getAnnotationCellule(getCelluleGrilleDemineur(grille, voisin)) == const.FLAG:
                nb_flags += 1
        if nb_flags == getContenuGrilleDemineur(grille, coordonnee):
            for voisin in getCoordonneeVoisinsGrilleDemineur(grille, coordonnee):
                if not isVisibleGrilleDemineur(grille, voisin) and getAnnotationCellule(getCelluleGrilleDemineur(grille, voisin)) != const.FLAG:
                    set_coordonnee.update(decouvrirGrilleDemineur(grille, voisin))
                    set_coordonnee.update(simplifierGrilleDemineur(grille, voisin))
    return set_coordonnee

def ajouterFlagsGrilleDemineur(grille: list, coordonnee: tuple) -> set:
    set_coordonnee = set()
    nb_non_decouvertes = 0
    if isVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee)) and getContenuGrilleDemineur(grille, coordonnee) > 0:
        for voisin in getCoordonneeVoisinsGrilleDemineur(grille, coordonnee):
            if not isVisibleGrilleDemineur(grille, voisin):
                nb_non_decouvertes += 1
        if nb_non_decouvertes == getContenuGrilleDemineur(grille, coordonnee):
            for voisin in getCoordonneeVoisinsGrilleDemineur(grille, coordonnee):
                if not isVisibleGrilleDemineur(grille, voisin) and getAnnotationCellule(getCelluleGrilleDemineur(grille, voisin)) != const.FLAG:
                    changeAnnotationCellule(getCelluleGrilleDemineur(grille, voisin))
                    set_coordonnee.add(voisin)
    return set_coordonnee

def simplifierToutGrilleDemineur(grille: list) -> tuple:
    set_coordonnee_visible = set()
    set_coordonnee_flag = set()
    modification = True
    while modification:
        modification = False
        for i in range(getNbLignesGrilleDemineur(grille)):
            for j in range(getNbColonnesGrilleDemineur(grille)):
                coordonnee = (i, j)
                if coordonnee not in set_coordonnee_visible or coordonnee not in set_coordonnee_flag:
                    visible_temp = simplifierGrilleDemineur(grille, coordonnee)
                    flag_temp = ajouterFlagsGrilleDemineur(grille, coordonnee)
                    if visible_temp or flag_temp:
                        modification = True
                        set_coordonnee_visible.update(visible_temp)
                        set_coordonnee_flag.update(flag_temp)
    return (set_coordonnee_visible, set_coordonnee_flag)








