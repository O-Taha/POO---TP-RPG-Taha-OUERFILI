from personnage import *  #Ne pas oublier de mettre toutes les classes à importer, pas juste "Personnage"
import random

def random_personnage() -> Personnage:
    random_pv = random.randint(1, 100)
    random_nom = "Personnage" + str(random.randint(1, 100))
    return Personnage(pv=random_pv, nom=random_nom)

def main():
    ##################################
    #Initialiser les personnages ici!#
    ##################################
    p = random_personnage()
    print(p)
    p.ajouter_pv(10)
    print(p)
    p.se_reposer()
    print(p)

    ############
    #Question 1#
    ############
    # Modéliser les différents personnages      
        # -> ToDo : Mettre au propre sur Draw.io
    # Veiller à avoir plusieurs personnages de chaque type 
        # (par exemple plusieurs guerriers avec des caractéristiques/attaques différentes).
        # -> Instancier
    # Cette modélisation devra utiliser des classes abstraites et interfaces et avoir au moins 4 niveaux de hiérarchie.
        # -> Un héritage d'interface est bien un niveau de hiérarchie ?
    # Coder en Python cette modélisation. 
    # Tester vos classes avec pytest.

    victime = Soigneur(10, "Mamie", 50)
    aggresseur = Guerrier(10, "Voleur", 20)
    aggresseur.attaquer(victime)
    print(victime)
    print(aggresseur)
    victime.soigner(victime)
    print(victime)
    genie = Paladin(20, "Astronaute", 30, 10)
    print(genie)
    

if __name__ == "__main__":
    main()
