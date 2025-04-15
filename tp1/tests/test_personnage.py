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
    try:
        aggresseur.attaquer(victime)
    except FailedActionException as f:
        print(f)
    assert victime.pv <= 10

def test_soigner():
    victime = Soigneur(0, "Mamie")
    docteur = Soigneur(10, "Médecin", 0, 0, 10)
    try:
        docteur.soigner(victime)
    except FailedActionException as f:
        print(f)
    assert victime.pv == 10

def test_paladin():
    vindicative = Paladin(100, "Super Mamie", 0, 0, 50)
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
    try:
        perso1.attaquer(perso2)
    except FailedActionException as f:
        print(f)
    print(perso1)
    assert perso2.pv >= 90

    inchange = perso2.pv
    perso2.bouger(20,0)
    try:
        perso1.attaquer(perso2)
    except FailedActionException as f:
        print(f)
    assert Personnage.distance(perso1, perso2) > 10
    assert perso2.pv == inchange

def test_martyr():
    perso1 = Martyr(100, "1")
    perso2 = Guerrier(100, "2", 1, 0)
    try:
        perso1.attaquer(perso2)
    except FailedActionException as f:
        print(f)
    assert perso1.pv < 100 and perso2.pv < 100

def test_soin_distance():
    perso1 = Soigneur(100, "1", 20, 0, 10)
    perso2 = Guerrier(10, "2", 1, 0)
    try:
        perso1.soigner(perso2)
    except FailedActionException as f:
        print(f)
    assert perso2.pv == 10
    perso1.bouger(-20,0)
    try:
        perso1.soigner(perso2)
    except FailedActionException as f:
        print(f)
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

def test_tri_equipe():
    p0 = Soigneur(10, "0", 0.0, 0.0, 90)
    p1 = Soigneur(20, "1", 0.0, 0.0, 80)
    p2 = Soigneur(30, "2", 0.0, 0.0, 70)
    p3 = Martyr(40, "3", 0.0, 0.0, 60)
    p4 = Martyr(50, "4", 0.0, 0.0, 50)
    p5 = Martyr(60, "5", 0.0, 0.0, 40)
    p6 = Guerrier(70, "6", 0.0, 0.0, 30)
    p7 = Guerrier(80, "7", 0.0, 0.0, 20)
    p8 = Guerrier(90, "8", 0.0, 0.0, 10)
    p9 = Paladin(91, "9", 0.0, 0.0, 9)
    p10 = Paladin(92, "10", 0.0, 0.0, 8)
    p11 = Paladin(93, "11", 0.0, 0.0, 7)
    Team = Equipe(p0,p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11)
    
    Team.trier("PV")
    assert Team.membres == [p0,p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11]

    Team.trier("stats")
    assert Team.membres == [p11, p10, p9, p8, p7, p6, p5, p4, p3, p2, p1, p0]

    Team.trier("type")
    assert Team.membres == [p9, p10, p11, p6, p7, p8, p3, p4, p5, p0, p1, p2]

def test_lambda():
    p1 = Guerrier(1, "1")
    p1.ajouter_action(lambda a, b: a + b)
    x = p1._action(1,2)
    assert x == 3

    p3 = Guerrier(1, "1")
    p3.ajouter_action(lambda name: "Bonjour " + name)
    print(p3._action("Hector"))
    
    p4 = Guerrier(1, "1")
    p4.ajouter_action(lambda obj, val: obj.ajouter_pv(val))
    p4._action(p3, 10)
    assert p3.pv == 11

def test_exception():
    try:
        p1 = Soigneur(20, "1", 0.0, 0.0, 80)
        p1.ajouter_pv(-100)
    except (HealedException, DeathException):
        assert (p1.pv < 100) or (p1.pv > 0)

def test_outer_exception():
    p1 = Soigneur(20, "1", 0.0, 0.0, 800)
    p2 = Guerrier(20, "2", 0.0, 0.0, 800)
    p2.attaquer(p1)
    assert p1.pv == 0
    
    p3 = Soigneur(20, "1", 0.0, 0.0, 800)
    p4 = Guerrier(100, "2", 0.0, 0.0, 800)
    p3.soigner(p4)
    assert p4.pv == 100




