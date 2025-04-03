import random
import math
from typing import Optional

class Personnage:
    
    @classmethod
    def rand(cls, a: int, b: int):
        random.seed()
        return random.randint(a, b)
    
    @classmethod
    def distance(cls, perso1, perso2) -> float:
        return math.sqrt(((perso1._x)-(perso2._x))**2 + ((perso1._y)-(perso2._y))**2)
    
    def __init__(self, pv: int = random.randint(10, 100), nom: str = str(random.randint(0, 100)), x: float = 0.0, y: float = 0.0):
        self._pv = pv
        self._nom = nom
        self._x = x
        self._y = y
        # Les champs ci-dessous sont pour l'instant inutilisés
        self._stats = ""
        self._action = "Naissance"
    
    def bouger(self, dx: float, dy: float):
        self._x += dx
        self._y += dy

    @property
    def pv(self):
        return self._pv

    @property
    def x(self):
        return self._x
    
    @property
    def y(self):
        return self._y
    
    def ajouter_pv(self, pv: int):
        self._pv += pv
    
    def se_reposer(self):
        return self.ajouter_pv(Personnage.rand(5, 10))

    def __str__(self) -> str:
        return f"\nNom: {self._nom}\n\tClasse: {type(self)}\n\tAction: {self._action}\n\t\t| PV: {self._pv}\n\t\t| Position: ({self._x}, {self._y})"


class Equipe:
    
    nb: int = 0

    def __init__(self, *args: tuple[Personnage]):
        self._membres = list()
        Equipe.nb += 1
        self.nom = f"Equipe {Equipe.nb}"

        for p in args:
            self._membres.append(p)
        self._taille = len(self._membres)

    @property
    def membres(self):
        return self._membres
    
    @property
    def taille(self):
        return self._taille
    
    def __str__(self) -> str:
        listeMembres: str = f"_________________\n|\t{self.nom}\t|\n__ Taille : {self._taille} __\n\n=========================================="
        for p in self._membres:
            listeMembres += Personnage.__str__(p)
        listeMembres += "\n==========================================\n"
        return listeMembres
    
    def ajouter(self, *args: tuple[Personnage]):
        self._membres.extend(args)
        self._taille = len(self._membres)

    def retirer(self, *args: tuple[Personnage]):
        for p in args:
            try:
                self._membres.remove(p)
            except:
                print("Rien à retirer...")
        self._taille = len(self._membres)
    

#################################
#Classes abstraites & Interfaces#
#################################

class IAttaquer():
    def attaquer(personnage: Personnage):
        raise NotImplementedError

class ISoigner():
    def soigner(personnage: Personnage):
        raise NotImplementedError

##############
#Sous-Classes#
##############

class Guerrier(Personnage, IAttaquer):
    def __init__(self, pv: int = random.randint(10, 100), nom: str = str(random.randint(0, 100)), x: float = 0.0, y: float = 0.0, atk = Personnage.rand(10, 40)):
        Personnage.__init__(self, pv, nom, x, y)
        self._atk = atk
        self._stats = f"\n\t\t| Points d'attaque: {self._atk}"

    def attaquer(self, other: Personnage):
        # Calcul d'une distance aléatoire
        self.bouger(Personnage.rand(-1, 1),Personnage.rand(-1, 1))
        other.bouger(Personnage.rand(-1, 1),Personnage.rand(-1, 1))

        # Obligation d'une distance non-nulle
        if (Personnage.distance(self, other) == 0):  
            other.bouger(1,1)
        dist = Personnage.distance(self, other)

        if (dist < 10):
            return other.ajouter_pv(-(self._atk)//int(dist+1))
            # 10 * dist = pourcentage d'éloignement (de 0 à 100%)
            # attaque inversement proportionnelle
                # * 10 pour augmenter les dégats
        print("Attaque échouée...")

    def __str__(self) -> str:
        return Personnage.__str__(self) + self._stats

###################################################################################

class Soigneur(Personnage, ISoigner):
    def __init__(self, pv: int = random.randint(10, 100), nom: str = str(random.randint(0, 100)), x: float = 0.0, y: float = 0.0, soin = Personnage.rand(10, 40)):
        Personnage.__init__(self, pv, nom, x, y)
        self._soin = soin
        self._stats = f"\n\t\t| Points de soin: {self._soin}"
        #self._action = ""

    def soigner(self, other: Personnage):
        # Calcul d'une distance aléatoire
        self.bouger(Personnage.rand(-1, 1),Personnage.rand(-1, 1))
        other.bouger(Personnage.rand(-1, 1),Personnage.rand(-1, 1))

        dist = Personnage.distance(self, other)

        if (dist < 10):
            return other.ajouter_pv(self._soin)
        print("Soin échoué...")

    def __str__(self) -> str:
        return Personnage.__str__(self) + self._stats

###################################################################################

class Paladin(Personnage, IAttaquer, ISoigner):
    def __init__(self, pv: int = random.randint(10, 100), nom: str = str(random.randint(0, 100)), x: float = 0.0, y: float = 0.0, atk: int = Personnage.rand(20, 80), soin: Optional[int] = None):
        Personnage.__init__(self, pv, nom, x, y)
        self._atk = atk
        self._soin = 100 - atk
        self._stats = f"\n\t\t| Points d'attaque: {self._atk}\n\t\t| Points de soin: {self._soin}"

    def attaquer(self, other: Personnage):
        other.ajouter_pv(-(self._atk))
    
    def soigner(self, other: Personnage):
        other.ajouter_pv(self._soin)
    
    def __str__(self) -> str:
        return Personnage.__str__(self) + self._stats

###################################################################################

class Martyr(Guerrier):
    def __init__(self, pv: int = random.randint(10, 100), nom: str = str(random.randint(0, 100)), x: float = 0.0, y: float = 0.0, atk = Personnage.rand(30, 60)):
        Guerrier.__init__(self, pv, nom, x, y, atk)

    def attaquer(self, other: Personnage):
        # Calcul d'une distance aléatoire
        self.bouger(Personnage.rand(-1, 1),Personnage.rand(-1, 1))
        other.bouger(Personnage.rand(-1, 1),Personnage.rand(-1, 1))

        # Obligation d'une distance non-nulle
        if (Personnage.distance(self, other) == 0):
            other.bouger(1,1)
        dist = Personnage.distance(self, other)

        if (dist < 10):
            dommages = -(self._atk)//int(dist+1)
            self.ajouter_pv(dommages//10)
            return other.ajouter_pv(dommages)
            # 10 * dist = pourcentage d'éloignement (de 0 à 100%)
            # attaque inversement proportionnelle
                # * 10 pour augmenter les dégats
        print("Attaque échouée...")

    def __str__(self) -> str:
        return Personnage.__str__(self) + self._stats
