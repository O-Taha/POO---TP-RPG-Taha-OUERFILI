import random
import math

class Personnage:
    
    @classmethod
    def distance(cls, perso1, perso2) -> float:
        return math.sqrt(((perso1.__x)-(perso2.__x))**2 + ((perso1.__y)-(perso2.__y))**2)
    
    def __init__(self, pv: int, nom: str, x: float = 0.0, y: float = 0.0):
        self.__pv = pv
        self.__nom = nom
        self.__x = x
        self.__y = y

        self.__stats = ""
        self.__action = "Naissance"
    
    def bouger(self, dx: float, dy: float):
        self.__x += dx
        self.__y += dy

    @property
    def pv(self):
        return self.__pv

    @property
    def x(self):
        return self.__x
    
    @property
    def y(self):
        return self.__y
    
    def ajouter_pv(self, pv: int):
        self.__pv += pv
    
    def se_reposer(self):
        return self.ajouter_pv(random.randint(5, 10))

    def __str__(self) -> str:
        return f"\nNom: {self.__nom}\n\tClasse: {type(self)}\n\tAction: {self.__action}\n\t\t| PV: {self.__pv}\n\t\t| Position: ({self.__x}, {self.__y})"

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
    def __init__(self, pv: int, nom: str, x: float = 0, y: float = 0, atk = random.randint(10, 40)):
        Personnage.__init__(self, pv, nom, x, y)
        self.__atk = atk
        self.__stats = f"\n\t\t| Points d'attaque: {self.__atk}"

    def attaquer(self, other: Personnage):
        # Calcul d'une distance aléatoire
        self.bouger(random.randint(-1, 1),random.randint(-1, 1))
        other.bouger(random.randint(-1, 1),random.randint(-1, 1))

        # Obligation d'une distance non-nulle
        if (Personnage.distance(self, other) == 0):  
            other.bouger(1,0)
        dist = Personnage.distance(self, other)

        if (dist < 10):
            return other.ajouter_pv(-(self.__atk)//int(dist))
            # 10 * dist = pourcentage d'éloignement (de 0 à 100%)
            # attaque inversement proportionnelle
                # * 10 pour augmenter les dégats
        print("Attaque échouée...")

    def __str__(self) -> str:
        return Personnage.__str__(self) + self.__stats

###################################################################################

class Soigneur(Personnage, ISoigner):
    def __init__(self, pv: int, nom: str, x: float = 0, y: float = 0, soin = random.randint(10, 40)):
        Personnage.__init__(self, pv, nom, x, y)
        self.__soin = soin
        self.__stats = f"\n\t\t| Points de soin: {self.__soin}"
        #self.__action = ""

    def soigner(self, other: Personnage):
        other.ajouter_pv(self.__soin)

    def __str__(self) -> str:
        return Personnage.__str__(self) + self.__stats

###################################################################################

class Paladin(Personnage, IAttaquer, ISoigner):
    def __init__(self, pv: int, nom: str, x: float = 0, y: float = 0, atk = random.randint(10, 80), soin = random.randint(10, 80)):
        Personnage.__init__(self, pv, nom, x, y)
        self.__atk = atk
        self.__soin = soin
        self.__stats = f"\n\t\t| Points d'attaque: {self.__atk}\n\t\t| Points de soin: {self.__soin}"

    def attaquer(self, other: Personnage):
        other.ajouter_pv(-(self.__atk))
    
    def soigner(self, other: Personnage):
        other.ajouter_pv(self.__soin)
    
    def __str__(self) -> str:
        return Personnage.__str__(self) + self.__stats

###################################################################################

class Martyr(Guerrier):
    def __init__(self, pv: int, nom: str, x: float = 0, y: float = 0, atk = random.randint(30, 60)):
        Personnage.__init__(self, pv, nom, x, y)
        self.__atk = atk
        self.__stats = f"\n\t\t| Points d'attaque: {self.__atk}"

    def attaquer(self, other: Personnage):
        # Calcul d'une distance aléatoire
        self.bouger(random.randint(-1, 1),random.randint(-1, 1))
        other.bouger(random.randint(-1, 1),random.randint(-1, 1))

        # Obligation d'une distance non-nulle
        if (Personnage.distance(self, other) == 0):  
            other.bouger(1,0)
        dist = Personnage.distance(self, other)

        if (dist < 10):
            dommages = -(self.__atk)//int(dist)
            self.ajouter_pv(dommages//10)
            return other.ajouter_pv(dommages)
            # 10 * dist = pourcentage d'éloignement (de 0 à 100%)
            # attaque inversement proportionnelle
                # * 10 pour augmenter les dégats
        print("Attaque échouée...")

    def __str__(self) -> str:
        return Personnage.__str__(self) + self.__stats
