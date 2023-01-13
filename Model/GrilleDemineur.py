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
    """
    Cette fonction construit une grille de démineur vide:  elle crée une liste de listes construites avec des cellules et retourne cette liste.
    :param nbLignes: Le nombre de lignes de la grille (int)
    :param nbColonnes: Le nombre de colonnes de la grille (int)
    :return: La grille de démineur vide sous forme de liste de listes de cellules
    """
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

def getNbLignesGrilleDemineur(grille: list) -> int:
    """
    Cette fonction renvoie le nombre de lignes de la grille passée en paramètre.
    :param grille: La grille de démineur (list)
    :return: Le nombre de lignes de la grille (int)
    """
    if not type_grille_demineur(grille):
        raise TypeError("getNbLignesGrilleDemineur : Le paramètre n’est pas une grille")
    return len(grille)

def getNbColonnesGrilleDemineur(grille: list) -> int:
    """
    Cette fonction renvoie le nombre de colonnes de la grille passée en paramètre.
    :param grille: La grille de démineur (list)
    :return: Le nombre de colonnes de la grille (int)
    """
    if not type_grille_demineur(grille):
        raise TypeError("getNbColonnesGrilleDemineur : Le paramètre n’est pas une grille")
    return len(grille[0])

def isCoordonneeCorrecte(grille: list, coordonnee: tuple) -> bool:
    """
    Cette fonction vérifie si une coordonnée est contenue dans une grille de démineur donnée.
    :param grille: La grille de démineur (list)
    :param coordonnee: La coordonnée à vérifier (tuple)
    :return: True si la coordonnée est correcte, False sinon
    """
    if not type_grille_demineur(grille) or not type_coordonnee(coordonnee):
        raise TypeError("isCoordonneeCorrecte : un des paramètres n’est pas du bon type.")
    if getLigneCoordonnee(coordonnee) < getNbLignesGrilleDemineur(grille) and getColonneCoordonnee(coordonnee) < getNbColonnesGrilleDemineur(grille):
        return True
    return False

def getCelluleGrilleDemineur(grille: list, coordonnee: tuple) -> dict:
    """
    Cette fonction renvoie la cellule se trouvant à la coordonnée passée en paramètre dans la grille passée en paramètre.
    :param grille: La grille de démineur (list)
    :param coordonnee: La coordonnée de la cellule à renvoyer (tuple)
    :return: La cellule correspondant à la coordonnée (dict)
    """
    if not type_grille_demineur(grille) or not type_coordonnee(coordonnee):
        raise TypeError("getCelluleGrilleDemineur : un des paramètres n’est pas du bon type.")
    if not isCoordonneeCorrecte(grille, coordonnee):
        raise IndexError("getCelluleGrilleDemineur : coordonnée non contenue dans la grille.")
    return grille[coordonnee[0]][coordonnee[1]]

def getContenuGrilleDemineur(grille: list, coordonnee: tuple) -> int:
    """
    Cette fonction renvoie le contenu de la cellule se trouvant à la coordonnée passée en paramètre dans la grille passée en paramètre.
    :param grille: La grille de démineur (list)
    :param coordonnee: La coordonnée de la cellule (tuple)
    :return: Le contenu de la cellule correspondant à la coordonnée (int)
    """
    return getContenuCellule(getCelluleGrilleDemineur(grille, coordonnee))

def setContenuGrilleDemineur(grille: list, coordonnee: tuple, contenu: int) -> None:
    """
    Cette fonction modifie le contenu de la cellule se trouvant à la coordonnée passée en paramètre dans la grille passée en paramètre
    avec le nouveau contenu.
    :param grille: La grille de démineur (list)
    :param coordonnee: La coordonnée de la cellule à changer (tuple)
    :param contenu: Le nouveau contenu de la cellule (int)
    :return: None
    """
    return setContenuCellule(getCelluleGrilleDemineur(grille, coordonnee), contenu)

def isVisibleGrilleDemineur(grille: list, coordonnee: tuple) -> bool:
    """
    Cette fonction renvoie True si la cellule se trouvant à la coordonnée passée en paramètre dans la grille passée
    en paramètre est visible, False sinon.
    :param grille: La grille de démineur (list)
    :param coordonnee: La coordonnée de la cellule à vérifier (tuple)
    :return: True si la cellule est visible, False sinon
    """
    return isVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee))

def setVisibleGrilleDemineur(grille: list, coordonnee: tuple, visible: bool) -> None:
    """
    Cette fonction  modifie la visibilité de la cellule se trouvant à la coordonnée passée en paramètre dans la grille passée en paramètre
    avec la nouvelle visibilité.
    :param grille: La grille de démineur (list)
    :param coordonnee: La coordonnée de la cellule à changer (tuple)
    :param visible: La nouvelle visibilité de la cellule (bool)
    :return: None
    """
    return setVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee), visible)

def contientMineGrilleDemineur(grille: list, coordonnee: tuple) -> bool:
    """
    Cette fonction renvoie True si la cellule se trouvant à la coordonnée passée en paramètre dans la grille passée
    en paramètre contient une mine, False sinon.
    :param grille: La grille de démineur (list)
    :param coordonnee: La coordonnée de la cellule à vérifier (tuple)
    :return: True si la cellule contient une mine, False sinon
    """
    return contientMineCellule(getCelluleGrilleDemineur(grille, coordonnee))

def getCoordonneeVoisinsGrilleDemineur(grille: list, coordonnee: tuple) -> list:
    """
    Cette fonction renvoie une liste des coordonnées des cellules voisines à une coordonnée donnée dans une grille.
    :param grille: La grille de démineur (list)
    :param coordonnee: La coordonnée de la cellule dont on veut les voisins (tuple)
    :return: La liste des coordonnées des cellules voisines (list)
    """
    if not type_grille_demineur(grille) or not type_coordonnee(coordonnee):
        raise TypeError("getCoordonneeVoisinsGrilleDemineur : un des paramètres n’est pas du bon type.")
    if not isCoordonneeCorrecte(grille, coordonnee):
        raise IndexError("getCoordonneeVoisinsGrilleDemineur : la coordonnée n’est pas dans la grille.")
    voisins = []
    for i in range(max(getLigneCoordonnee(coordonnee) - 1, 0), min(getLigneCoordonnee(coordonnee) + 1, len(grille) - 1) + 1):
        for j in range(max(getColonneCoordonnee(coordonnee) - 1, 0), min(getColonneCoordonnee(coordonnee) + 1, len(grille[0]) - 1) + 1):
            if (i, j) != coordonnee and isCoordonneeCorrecte(grille, (i, j)):
                voisins.append((i, j))
    return voisins

def placerMinesGrilleDemineur(grille: list, nb: int, coordonnee: tuple) -> None:
    """
    Cette fonction place un nombre donné de bombes dans une grille en évitant une coordonnée donnée.
    :param grille: La grille de démineur (list)
    :param nb: Le nombre de bombes à placer (int)
    :param coordonnee: La coordonnée à éviter (tuple)
    :return: None
    """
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
    """
    Cette fonction parcourt la grille passée en paramètre et pour chaque case qui ne contient pas de mine,
    elle compte le nombre de mines parmi les cases voisines. Elle met à jour la case avec le nombre de mines trouvées.
    :param grille: La grille de démineur (list)
    :return: None
    """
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
    """
    Cette fonction renvoie le nombre de mines présentes dans la grille.
    :param grille: La grille de démineur (list)
    :return: Le nombre de mines (int)
    """
    if not type_grille_demineur(grille):
        raise ValueError("getNbMinesGrilleDemineur : le paramètre n’est pas une grille.")
    nb_mines = 0
    for ligne in range(getNbLignesGrilleDemineur(grille)):
        for colonne in range(getNbColonnesGrilleDemineur(grille)):
            if contientMineGrilleDemineur(grille, (ligne, colonne)):
                nb_mines += 1
    return nb_mines

def getAnnotationGrilleDemineur(grille: list, coordonnee: tuple) -> str:
    """
    Cette fonction renvoie l’annotation de la cellule se trouvant à la coordonnée donnée dans la grille
    :param grille: la grille de démineur (list)
    :param coordonnee: la coordonnée de la cellule (tuple)
    :return: l'annotation de la cellule (str)
    """
    return getAnnotationCellule(getCelluleGrilleDemineur(grille, coordonnee))

def getMinesRestantesGrilleDemineur(grille: list) -> int:
    """
    Cette fonction renvoie le nombre de mines qui restent à marquer dans la grille passée en paramètre.
    Pour cela, la fonction compte le nombre nb de cellules contenant l’annotation const.FLAG et retourne le nombre total de mines – nb.
    :param grille: une grille de jeu de démineur (list)
    :return: le nombre de mines qui restent à trouver (int)
    """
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
    """
    Cette fonction vérifie si la partie de démineur est gagnée.
    Elle vérifie pour chaque cellule de la grille si ces conditions sont remplies :
    Si la cellule ne contient pas de mine et n'est pas visible ou si la cellule contient une mine et est marquée avec un drapeau et est visible.
    Si l'une de ces conditions est remplie pour une cellule, la partie n'est pas gagnée, sinon elle est gagnée.
    :param grille: grille de démineur (list)
    :return: True si la partie est gagnée, False sinon (bool)
    """
    for i in range(getNbLignesGrilleDemineur(grille)):
        for j in range(getNbColonnesGrilleDemineur(grille)):
            coordonnee = (i, j)
            if (not contientMineCellule(getCelluleGrilleDemineur(grille, coordonnee)) and not isVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee))) or (getContenuCellule(getCelluleGrilleDemineur(grille, coordonnee)) == const.ID_MINE and getAnnotationCellule(getCelluleGrilleDemineur(grille, coordonnee)) == const.FLAG and isVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee))):
                return False
    return True

def perduGrilleDemineur(grille: list) -> bool:
    """
    Cette fonction vérifie si la partie de démineur est perdue.
    Cela est vérifié en parcourant toutes les cellules de la grille
    et en vérifiant si une cellule contenant une mine est visible. Si c'est le cas, la fonction retourne True, sinon elle retourne False.
    :param grille: grille de démineur (list)
    :return: True si la partie est perdue, False sinon (bool)
    """
    for i in range(getNbLignesGrilleDemineur(grille)):
        for j in range(getNbColonnesGrilleDemineur(grille)):
            coordonnee = (i, j)
            if (contientMineCellule(getCelluleGrilleDemineur(grille, coordonnee)) and isVisibleCellule(getCelluleGrilleDemineur(grille, coordonnee))):
                return True
    return False

def reinitialiserGrilleDemineur(grille: list) -> None:
    """
    Cette fonction permet de réinitialiser toutes les cellules de la grille, cest-à-dire qu'elle remet à leur état initial, non visibles et sans annotation.
    :param grille: la grille de démineur (list)
    :return: None
    """
    for i in range(getNbLignesGrilleDemineur(grille)):
        for j in range(getNbColonnesGrilleDemineur(grille)):
            coordonnee = (i, j)
            reinitialiserCellule(getCelluleGrilleDemineur(grille, coordonnee))
    return None

def decouvrirGrilleDemineur(grille: list, coordonnee: tuple) -> set:
    """
    Cette fonction découvre (rend visible) la cellule correspondant à la coordonnée passée en paramètre. Si cette cellule contient 0 mine dans le
    voisinage, la fonction découvre les cellules dans le voisinage. Si une des cellules du voisinage contient 0 mine, on relance le processus.
    :param grille: la grille de démineur (list)
    :param coordonnee: la coordonnée de la cellule à découvrir (tuple)
    :return: un ensemble des coordonnées des cellules qui ont été découvertes (set)
    """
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
    """
    Cette fonction vérifie déjà que la case cliquée est bien visible. Si ce
    n’est pas le cas, elle ne fait rien (elle retourne un ensemble vide). Dans le cas où la case est visible,
    la fonction compte le nombre de drapeaux dans le voisinage de cette case. Si ce nombre
    correspond exactement au contenu de la case, la fonction rend toutes les autres cases voisines
    visibles. On relance alors le procédé sur les cases rendues visibles. La fonction retourne
    l’ensemble des coordonnées des cases rendues visibles pour que l’application puisse mettre à
    jour l’interface graphique.
    :param grille: la grille de démineur (list)
    :param coordonnee: la coordonnée de la cellule (tuple)
    :return: l'ensemble des coordonnées des cellules découvertes (set)
    """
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
    """
    Si le contenu de la cellule correspond au nombre de cases non découvertes dans le voisinage, alors la
    fonction place un drapeau sur celles qui n’en n’ont pas. La fonction retourne l’ensemble des
    coordonnées des cellules sur lesquelles elle a placé un drapeau (pour que l’interface graphique puisse les mettre à jour).
    :param grille: la grille de démineur (list)
    :param coordonnee: la coordonnée de la cellule (tuple)
    :return: l'ensemble des coordonnées des cellules sur lesquelles un drapeau a été ajouté (set)
    """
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
    """
    Cette fonction parcourt toutes les cellules de la grille et tente de les simplifier en appelant simplifierGrilleDemineur
    et ajouterFlagsGrilleDemineur. Tant qu’il y a des modifications, la fonction reparcourt les cellules pour trouver des simplifications…
    :param grille: la grille de démineur (list)
    :return: un tuple contenant deux sets de coordonnées, le premier correspond aux cellules qui ont été découvertes lors de la simplification,
    le second correspond aux cellules qui ont eu leur annotation changée en "FLAG" lors de la simplification.
    """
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








