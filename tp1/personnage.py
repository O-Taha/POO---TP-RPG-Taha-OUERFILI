import random

class Personnage:
    def __init__(self, pv: int, nom: str, x: int = 0, y: int = 0):
        self.__pv = pv
        self.__nom = nom

        self.__stats = ""
        self.__action = "Naissance"
        self.__x = x
        self.__y = y

    
    @property
    def pv(self):
        return self.__pv
    
    def ajouter_pv(self, pv: int):
        self.__pv += pv
    
    def se_reposer(self):
        pass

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
    def __init__(self, pv: int, nom: str, x: int = 0, y: int = 0, atk = random.randint(10, 90)):
        Personnage.__init__(self, pv, nom)
        self.__atk = atk
        self.__stats = f"\n\t\t| Points d'attaque: {self.__atk}"

    def attaquer(self, other: Personnage):
        other.ajouter_pv(-(self.__atk))

    def __str__(self) -> str:
        return Personnage.__str__(self) + self.__stats

class Soigneur(Personnage, ISoigner):
    def __init__(self, pv: int, nom: str, x: int = 0, y: int = 0, soin = random.randint(10, 90)):
        Personnage.__init__(self, pv, nom)
        self.__soin = soin
        self.__stats = f"\n\t\t| Points de soin: {self.__soin}"
        #self.__action = ""

    def soigner(self, other: Personnage):
        other.ajouter_pv(self.__soin)

    def __str__(self) -> str:
        return Personnage.__str__(self) + self.__stats

class Paladin(Personnage, IAttaquer, ISoigner):
    def __init__(self, pv: int, nom: str, x: int = 0, y: int = 0, atk = random.randint(10, 90), soin = random.randint(10, 90)):
        Personnage.__init__(self, pv, nom)
        self.__atk = atk
        self.__soin = soin
        self.__stats = f"\n\t\t| Points d'attaque: {self.__atk}\n\t\t| Points de soin: {self.__soin}"

    def attaquer(self, other: Personnage):
        other.ajouter_pv(-(self.__atk))
    
    def soigner(self, other: Personnage):
        other.ajouter_pv(self.__soin)
    
    def __str__(self) -> str:
        return Personnage.__str__(self) + self.__stats
