from arene import *
from personnage import *
from evenement import *

def main():

	# instanciation d’une Arene avec un nombre maximum de tours défini;
	arene = Arene(200)

	# instanciation d’au moins 4 Personnage différents et ajout à l’Arene ;
	for i in range(4):
		perso = Personnage(100, str(i))
		arene.ajouter_personnage(perso)

	# instanciation des différents Evenement et ajout à l’Arene ;
	incendie = Incendie()
	arene.ajouter_evenement(incendie)
	
	soin = Soin()
	arene.ajouter_evenement(soin)

	esquive = Esquive()
	arene.ajouter_evenement(esquive)

	arene.selectionner_evenement() # Comme on doit d'abord ajouter les evenements (dans le main) pour en
								   # sélectionner, la sélection doit aussi se faire en dehors du main

	# lancement du match dans l’Arene ;
	arene.combat()

	# affichage du déroulement du match tour par tour;
		# => Ajout de "print(perso1, perso2)" dans Arene.tour() pour afficher l'état des personnages à chaque tour
	
	# affichage du gagnant, s’il y en a un, ou du message approprié si le nombre maximum de tours est atteint.
	# Si on atteint cette ligne, impossible que gagant soit None, on peut directement l'utiliser
	print("\nLe gagnant est...", arene.gagnant())

if __name__ == "__main__":
    main()
