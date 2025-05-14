import random
import math
from typing import Optional

class Personnage:
    
    nb: int = 0

    @classmethod
    def rand(cls, a: int, b: int):
        random.seed()
        return random.randint(a, b)
    
    @classmethod
    def distance(cls, perso1, perso2) -> float:
        return math.sqrt(((perso1._x)-(perso2._x))**2 + ((perso1._y)-(perso2._y))**2)
    
    @classmethod
    def clamp(cls, n, mini, maxi): # https://stackoverflow.com/questions/4092528/how-can-i-clamp-clip-restrict-a-number-to-some-range
        return max(mini, min(n, maxi))
    
    def __init__(self, pv: int = 100, nom: str = None, x: float = 0.0, y: float = 0.0):
        
        Personnage.nb += 1
        
        if nom is None:
            self._nom = f"Perso {Personnage.nb}"
        else:
            self._nom = str(nom)
        self._x = float(x)
        self._y = float(y)
        self._stats = "" # Initialisé ici pour être hérité des sous-classes
        self._action = None 
        if (pv > 100): 
            raise HealedException(self)
        elif (pv <= 0):
            raise DeathException(self)
        else:
            self._pv = int(pv)
        self._pv_max = 100
    
    def bouger(self, dx: float, dy: float):
        self._x += dx
        self._y += dy

    @property
    def pv(self):
        return self._pv
    
    @property
    def pv_max(self):
        return self._pv_max

    @pv.setter
    def pv(self, val):
        self._pv = val
        if (self._pv > 100): 
            raise HealedException(self)
        elif (self._pv <= 0):
            raise DeathException(self)

    @property
    def x(self):
        return self._x
    
    @property
    def y(self):
        return self._y
    
    @property
    def nom(self):
        return self._nom
    
    def ajouter_pv(self, pv: int):
        try:
            self.pv += int(pv)
        except HealedException as h:
            print(h)
        except DeathException as d:
            print(d)
            raise DeathException(self)
        finally:
            final_pv = Personnage.clamp(self.pv, 0, 100)
            self.pv = final_pv
    
    def attaquer(self, other):  
        try: 
            other.ajouter_pv(-10)
        except DeathException as d:
            print(d)
            del d.chara

    def __str__(self) -> str:
        return f"\nNom: {self._nom}\n\tClasse: {type(self).__name__}\n\t| PV: {self._pv}\n\t| Position: ({self._x}, {self._y})"

###########################
#Exceptions personnalisées#
###########################

class DeathException(Exception):
    def __init__(self, chara: Personnage):
        self.chara = chara
        Exception.__init__(self, f"{chara.nom} est mort...\n")

class HealedException(Exception):
    def __init__(self, chara: Personnage):
        self.chara = chara
        Exception.__init__(self, f"{chara.nom} est gonflé à bloc !\n")
