from tp1.personnage import * #Ne pas oublier de mettre toutes les classes à importer, pas juste "Personnage"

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
    aggresseur = Guerrier(10, "Voleur", None, None, 10)
    aggresseur.attaquer(victime)
    assert victime.pv == 0

def test_soigner():
    victime = Soigneur(0, "Mamie", 10)
    docteur = Soigneur(10, "Médecin", None, None, 10)
    docteur.soigner(victime)
    assert victime.pv == 10

def test_paladin():
    vindicative = Paladin(100, "Super Mamie", None, None, 50, 50)
    aggresseur = Guerrier(10, "Voleur", 10)
    vindicative.attaquer(aggresseur)
    assert aggresseur.pv <= 0