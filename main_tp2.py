import random
from tp1.personnage import *

def all_subclasses(cls):
    return set(cls.__subclasses__()).union(
        [s for c in cls.__subclasses__() for s in all_subclasses(c)])

if __name__ == '__main__':
    liste_des_classes_perso = all_subclasses(Personnage)
    nb_classes_persos = len(liste_des_classes_perso)
    nb_total_persos = 15
    taille_equipe = 5
    persos = []
    
    # Création des personnages
    for i in range(nb_total_persos):
        persos.append(random.choice(list(liste_des_classes_perso))())

    # Création de 2 équipes
    equipe1 = Equipe()
    equipe2 = Equipe()

    # Affectation des personnages aux équipes
    for p in persos:
        if random.randint(0, 1):
            equipe1.ajouter(p)
        else:
            equipe2.ajouter(p)

    print(equipe1)
    print(equipe2)
            
