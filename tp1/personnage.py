class Personnage:
    def __init__(self, pv: int, nom: str):
        self.__pv = pv
        self.__nom = nom
        self.__action = "Naissance"
    
    @property
    def pv(self):
        return self.__pv
    
    def ajouter_pv(self, pv: int):
        self.__pv += pv
    
    def se_reposer(self):
        pass

    def __str__(self) -> str:
        return f"nom: {self.__nom}\nPV: {self.__pv}"

"""""""""""""""""""""""""""""""""
"Classes abstraites & Interfaces"
"""""""""""""""""""""""""""""""""

class IAttaquer():
    def attaquer(personnage: Personnage):
        raise NotImplementedError

class ISoigner():
    def soigner(personnage: Personnage):
        raise NotImplementedError

""""""""""""""
"Sous-Classes"
""""""""""""""

class Guerrier(Personnage, IAttaquer):
    def __init__(self, pv, nom, atk):
        Personnage.__init__(self, pv, nom)
        self.__atk = atk

    def attaquer(self, other: Personnage):
        other.ajouter_pv(-(self.__atk))

class Soigneur(Personnage, ISoigner):
    def __init__(self, pv, nom, soin):
        Personnage.__init__(self, pv, nom)
        self.__soin = soin
        #self.__action = ""

    def soigner(self, other: Personnage):
        other.ajouter_pv(self.__soin)

class Paladin(Personnage, IAttaquer, ISoigner):
    def __init__(self, pv, nom, atk, soin):
        Personnage.__init__(self, pv, nom)
        self.__atk = atk
        self.__soin = soin

    def attaquer(self, other: Personnage):
        other.ajouter_pv(-(self.__atk))
    
    def soigner(self, other: Personnage):
        other.ajouter_pv(self.__soin)
