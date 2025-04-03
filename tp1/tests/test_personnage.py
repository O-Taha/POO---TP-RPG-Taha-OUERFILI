from tp1.personnage import * #Ne pas oublier de mettre toutes les classes à importer, pas juste "Personnage"
import math

def test_ajouter_pv():
    pv_initial = 10
    pv_ajout = 5
    p = Personnage(pv=pv_initial, nom="Personnage")
    p.ajouter_pv(pv_ajout)
    assert p.pv == pv_initial + pv_ajout
    
def test_se_reposer():
    p = Personnage(pv=10, nom="Personnage")
    initial_pv = 10
    p.se_reposer()
    assert p.pv > initial_pv

def test_attaquer():
    victime = Soigneur(10, "Mamie")
    aggresseur = Guerrier(10, "Voleur", 0, 0, 10)
    aggresseur.attaquer(victime)
    assert victime.pv <= 10

def test_soigner():
    victime = Soigneur(0, "Mamie")
    docteur = Soigneur(10, "Médecin", 0, 0, 10)
    docteur.soigner(victime)
    assert victime.pv == 10

def test_paladin():
    vindicative = Paladin(100, "Super Mamie", None, None, 50)
    aggresseur = Guerrier(50, "Voleur", 10)
    assert vindicative._atk == 100 - vindicative._soin
    vindicative.attaquer(aggresseur)
    assert aggresseur.pv == 0
    vindicative.soigner(aggresseur)
    assert aggresseur.pv == 50

def test_distance():
    perso1 = Guerrier(100, "1")
    perso2 = Guerrier(100, "2", 1, 0)
    assert perso2.x == 1 and perso2.y == 0
    assert Personnage.distance(perso1, perso2) == 1
    perso2.bouger(0, 1)
    assert Personnage.distance(perso1, perso2) == math.sqrt(2)

def test_attaque_distance():
    perso1 = Guerrier(100, "1", 0, 0, 10)
    perso2 = Guerrier(100, "2", 1, 0)
    perso1.attaquer(perso2)
    print(perso1)
    assert perso2.pv >= 90

    inchange = perso2.pv
    perso2.bouger(20,0)
    perso1.attaquer(perso2)
    assert Personnage.distance(perso1, perso2) > 10
    assert perso2.pv == inchange

def test_martyr():
    perso1 = Martyr(100, "1")
    perso2 = Guerrier(100, "2", 1, 0)
    perso1.attaquer(perso2)
    assert perso1.pv < 100 and perso2.pv < 100

def test_soin_distance():
    perso1 = Soigneur(100, "1", 20, 0, 10)
    perso2 = Guerrier(10, "2", 1, 0)
    perso1.soigner(perso2)
    assert perso2.pv == 10
    perso1.bouger(-20,0)
    perso1.soigner(perso2)
    assert perso2.pv >= 10

def test_equipe():
    Simon = Paladin(100, "Simon")
    Sullayman = Paladin(100, "Sullayman")
    Nadir = Guerrier(100, "Nadir")
    Taha = Soigneur(100, "Taha")

    Potos = Equipe(Simon)
    assert Potos.membres[0] == Simon
    Potos.ajouter(Sullayman, Nadir, Taha)
    assert Potos.taille == 4
    Potos.retirer(Taha)
    assert Potos.taille == 3