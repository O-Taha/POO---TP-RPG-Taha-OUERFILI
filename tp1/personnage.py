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
    
    def bouger(self, dx: float, dy: float):
        self._x += dx
        self._y += dy

    @property
    def pv(self):
        return self._pv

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
            raise HealedException(self)
        except DeathException as d:
            print(d)
            raise DeathException(self)
        finally:
            final_pv = Personnage.clamp(self.pv, 0, 100)
            self.pv = final_pv
    
    def se_reposer(self):
        try:
            self.ajouter_pv(Personnage.rand(5, 10))
        except HealedException as h:
            raise

    def ajouter_action(self, custom_func):
        self._action = custom_func

    def __str__(self) -> str:
        return f"\nNom: {self._nom}\n\tClasse: {type(self).__name__}\n\t| PV: {self._pv}\n\t| Position: ({self._x}, {self._y})"


class Equipe:

    nb: int = 0 # Nombre d'instances pour nommer l'équipe
    
    @classmethod
    def index_tri_classe(self, p: Personnage):
        index = 0
        if hasattr(p, "_atk"):
            index += 1000
            if hasattr(p, "_soin"): # is Paladin
                index += 300
            if p.__class__ is Guerrier:
                index += 200
            if p.__class__ is Martyr:
                index += 100
            index += p._atk # Pour trier en fonction des points
        else: # is Soigneur
            index += getattr(p, "_soin", 0)
            index += p._soin # Pour trier en fonction des points
        return index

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
            listeMembres += type(p).__str__(p)
            # Appeler la méthode str de Personnage n'affiche 
            # pas les stats supplémentaires !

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
    
    def trier(self, m: str):
        mode = m.casefold()

        if "pv" in mode:
            print("Trié par PV")
            self._membres.sort(key = lambda perso: perso._pv)

        elif ("points"in mode) or ("stats" in mode):
            print("Trié par stats")
            self._membres.sort(key = lambda perso: getattr(perso, "_atk", getattr(perso, "_soin", 0)))
            # Malheureusement impossible de faire elsif avec une lambda fonction...
            # (Utiliser une vraie fonction ?)

        elif ("type" in mode) or ("classe" in mode):
            print("Trié par classe")
            self._membres.sort(key = Equipe.index_tri_classe, reverse = True)
            # Tri dans l'ordre : Paladin Guerrier Martyr Soigneur
            # Si le perso possède atk : +10 pt
                # Si il possède soin (paladin) : +3
                # Si il est guerrier   : +2 pt
                # Si il est martyr    : +1 pt
            # => Reverse l'ordre
            # Sinon, (Soigneur) : +1pt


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

    noms = [
        "Bertram",
        "Ham",
        "Galeren",
        "Margre",
        "Bartlet",
        "Raoulin",
        "Raimond",
        "Raullin",
        "Guilhem",
        "Nicol",
        "Andreu",
        "Thoumassin"
    ]

    def __init__(self, pv: int = 100, nom: str = None, x: float = 0.0, y: float = 0.0, atk: Optional[int] = None):
        
        if nom is None:
            nom_rand = random.choice(Guerrier.noms)
            Guerrier.noms.remove(nom_rand)
            self._nom = nom_rand
        else:
            self._nom = nom

        Personnage.__init__(self, pv, self._nom, x, y)
        if atk is None:
            self._atk = Personnage.rand(10, 40)
        else:
            self._atk = atk
        self._stats = f"\n\t| Points d'attaque: {self._atk}"

    def attaquer(self, other: Personnage):
        # Calcul d'une distance aléatoire
        self.bouger(Personnage.rand(-1, 1),Personnage.rand(-1, 1))
        other.bouger(Personnage.rand(-1, 1),Personnage.rand(-1, 1))

        # Obligation d'une distance non-nulle
        if (Personnage.distance(self, other) == 0):  
            other.bouger(1,1)
        dist = Personnage.distance(self, other)

        if (dist < 10):
            try: 
                other.ajouter_pv(-(self._atk)//int(dist+1))
                # 10 * dist = pourcentage d'éloignement (de 0 à 100%)
                # attaque inversement proportionnelle
                    # * 10 pour augmenter les dégats
            except DeathException as d:
                raise
                # PAR PITIE, NE JAMAIS ECRIRE :
                # finally:
                #   return
                # Cela annule l'exception !
                # https://stackoverflow.com/questions/40416121/can-we-return-after-raise-statement
                # https://discuss.python.org/t/why-arent-exceptions-re-raised-if-finally-contains-a-return-break-continue/18164
        else:
            raise FailedActionException("Attaque")

    def __str__(self) -> str:
        return Personnage.__str__(self) + self._stats

###################################################################################

class Soigneur(Personnage, ISoigner):

    noms = [
        "Usiu",
        "Liel",
        "Ithuriel",
        "Arariel",
        "Oriphiel",
        "Arael",
        "Seraph",
        "Omniel",
        "Mydaiel",
        "Felice"
    ]

    def __init__(self, pv: int = 100, nom: str = None, x: float = 0.0, y: float = 0.0, soin: Optional[int] = None):
        
        if nom is None:
            nom_rand = random.choice(Soigneur.noms)
            Soigneur.noms.remove(nom_rand)
            self._nom = nom_rand
        else:
            self._nom = nom
        
        Personnage.__init__(self, pv, self._nom, x, y)
        
        if soin is None:
            self._soin = Personnage.rand(10, 40)
        else:
            self._soin = soin
        self._stats = f"\n\t| Points de soin: {self._soin}"

    def soigner(self, other: Personnage):
        # Calcul d'une distance aléatoire
        self.bouger(Personnage.rand(-1, 1),Personnage.rand(-1, 1))
        other.bouger(Personnage.rand(-1, 1),Personnage.rand(-1, 1))

        dist = Personnage.distance(self, other)

        if (dist < 10):
            try: 
                other.ajouter_pv(self._soin)
            except HealedException as h:
                raise
        else:
            raise FailedActionException("Soin")

    def __str__(self) -> str:
        return Personnage.__str__(self) + self._stats

###################################################################################

class Paladin(Personnage, IAttaquer, ISoigner):
    
    noms = [
        "Garnet",
        "Maucolyn",
        "Renfred",
        "Jacke",
        "Reynfrey",
        "Arnott",
        "Hermannus",
        "Umphrey",
        "Warnerus"
    ]

    def __init__(self, pv: int = 100, nom: str = None, x: float = 0.0, y: float = 0.0, atk: Optional[int] = None, soin: Optional[int] = None):
        
        if nom is None:
            nom_rand = random.choice(Paladin.noms)
            Paladin.noms.remove(nom_rand)
            self._nom = nom_rand
        else:
            self._nom = nom

        Personnage.__init__(self, pv, self._nom, x, y)
        if atk is None:
            self._atk = Personnage.rand(20, 80)
        else:
            self._atk = atk      
        self._soin = 100 - self._atk
        self._stats = f"\n\t| Points d'attaque: {self._atk}\n\t| Points de soin: {self._soin}"

    def attaquer(self, other: Personnage):  
        try: 
            other.ajouter_pv(-(self._atk))
        except DeathException as d:
            raise

    def soigner(self, other: Personnage): 
        try: 
            other.ajouter_pv(self._soin)
        except HealedException as h:
            raise
    
    def __str__(self) -> str:
        return Personnage.__str__(self) + self._stats

###################################################################################

class Martyr(Guerrier):

    noms = [
        "Reecs",
        "Bus",
        "Crirk",
        "Vosz",
        "Oird",
        "Uirx",
        "Sryc",
        "Olb",
        "Dots"
    ]

    def __init__(self, pv: int = 100, nom: str = None, x: float = 0.0, y: float = 0.0, atk: Optional[int] = None):
        
        if nom is None:
            nom_rand = random.choice(Martyr.noms)
            Martyr.noms.remove(nom_rand)
            self._nom = nom_rand
        else:
            self._nom = nom
        
        Guerrier.__init__(self, pv, self._nom, x, y, atk)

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
            try: 
                other.ajouter_pv(dommages) 
            except DeathException as d:
                raise
            else:
                try: 
                    self.ajouter_pv(dommages//10)
                    # 10 * dist = pourcentage d'éloignement (de 0 à 100%)
                    # attaque inversement proportionnelle
                    # * 10 pour augmenter les dégats
                except DeathException as d:
                    raise
        else:
            raise FailedActionException("Attaque")

    def __str__(self) -> str:
        return Personnage.__str__(self) + self._stats

###########################
#Exceptions personnalisées#
###########################

class DeathException(Exception):
    def __init__(self, chara: Personnage):
        Exception.__init__(self, f"{chara.nom} est mort...\n")

class HealedException(Exception):
    def __init__(self, chara: Personnage):
        Exception.__init__(self, f"{chara.nom} est gonflé à bloc !\n")

class FailedActionException(Exception):
    def __init__(self, action: str):
        Exception.__init__(self, action + " échoué(e)...\n")