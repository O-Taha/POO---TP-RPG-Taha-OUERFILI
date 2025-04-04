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
    """p = random_personnage()
    print(p)
    p.ajouter_pv(10)
    print(p)
    p.se_reposer()
    print(p)"""

    ############
    #Question 1#
    ############
    # Modéliser les différents personnages      
    # Veiller à avoir plusieurs personnages de chaque type 
        # (par exemple plusieurs guerriers avec des caractéristiques/attaques différentes).
        # -> Instancier
    # Cette modélisation devra utiliser des classes abstraites et interfaces et avoir au moins 4 niveaux de hiérarchie.
        # -> Un héritage d'interface est bien un niveau de hiérarchie ?
    # Coder en Python cette modélisation. 
    # Tester vos classes avec pytest.

    """victime = Soigneur(10, "Mamie")
    aggresseur = Guerrier(10, "Voleur")
    aggresseur.attaquer(victime)
    print(victime)
    print(aggresseur)
    genie = Paladin(20, "Astronaute", 30, 10)
    print(genie)"""
    
    ############
    #Question 3#
    ############
    # Implémenter des guerriers, soigneurs et paladins qui combattront et 
    # soigneront différemment les uns des autres. Voici quelques exemples :
        # l’attaquant ne blesse son adversaire que si celui-ci est proche : à chaque attaque on
        # pourra déterminer aléatoirement la distance entre les personnages
        # certains combattant font plus de dommages lorsqu’ils sont loin
        # certains combattants peuvent subir eux-mêmes des dommages lorsqu’ils attaquent
        # le soigneur ne peut soigner que si le blessé est proche
        # le soigneur perd des points de vie lorsqu’il soigne
        # la récupéation du blessé prend plusieurs jours
        # ...
    #Tester votre code avec pytest

    """
    # Testeur d'équilibrage des attaques
    perso1 = Guerrier(100, "1", 0, 0)
    perso2 = Guerrier(100, "2", 0, 0)
    for i in range(1, 6):
        print(f'\n---========== Attaque {i} ==========---')
        perso1.attaquer(perso2)
        print(perso1) # On s'assure visuellement que la position a changé aléatoirement
        print(perso2) 
    """
    # Mémo signature : (pv, nom, x, y, atk, soin)



    ############
    #Question 5#
    ############
    # Modifier votre programme pour que l’ensemble des personnages intervenant dans votre jeu soit
    # dynamique en utilisant la collection appropriée. Tester votre code avec pytest.

    """Simon = Paladin(100, "Simon")
    Sullayman = Paladin(100, "Sullayman")
    Nadir = Guerrier(100, "Nadir")
    Taha = Soigneur(100, "Taha")

    Vinh = Guerrier()

    Potos = Equipe(Simon)
    print(Potos)
    Potos.ajouter(Sullayman, Nadir, Taha)
    print(Potos)
    Potos.retirer(Vinh)
    print(Potos)"""
    
    ############
    #Question 6#
    ############
    # Trier l’ensemble des personnages selon différents critères :
    #     — le nombre de points de vie restant,
    #     — le nombre de points d’attaque ou de soin restant,
    #     — le type de personnage (soigneur ou guerier) et les points correspondants.
    # Tester votre code avec pytest.
    """Simon = Paladin(10, "Simon", 0.0, 0.0, 50)
    Sullayman = Paladin(20, "Sullayman", 0.0, 0.0, 20)
    Nadir = Guerrier(30, "Nadir")
    Taha = Soigneur(40, "Taha")
    Leo = Soigneur(40, "Leo", 0.0, 0.0)
    Bob = Martyr(40, "Bob")

    Potos = Equipe(Simon, Taha, Bob, Sullayman, Nadir)
    print(Potos)
    Potos.trier("classe")
    print(Potos)"""

    ############
    #Question 7#
    ############
    # Rajouter à votre code de quoi permettre de rajouter à la volée lors de la création des personnages
    # leur action en utilisant par exemple les fonctions lambda. Tester votre code avec pytest.
    p1 = Guerrier(1, "1")
    p1.ajouter_action(lambda name: "Bonjour " + name)
    print(p1._action("Hector"))
    p2 = Guerrier(1, "1")
    p1.ajouter_action(lambda obj, val: obj.ajouter_pv(val))
    p1._action(p2, 10)
    print(p2)
    
    ############
    #Question 8#
    ############
    # Ajouter ce qu’il faut pour traiter les exceptions. Tester votre code avec pytest.
    """
    def creerTaha(pv: int):
        pv_input = pv # Pour ne pas modifier le paramètre
        while (True):
            try:
                Taha = Soigneur(pv_input, 'Taha')
                break
            except OutOfRangePV as OOR:
                print(OOR)
                pv_input = int(input("Entrez une nouvelle valeur de PV:\n"))
        return Taha

    clone = creerTaha(-10)
    print(clone)"""

if __name__ == "__main__":
    main()
