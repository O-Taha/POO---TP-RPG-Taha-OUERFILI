import random
import math
from typing import Optional
from personnage import *
from evenement import *

#Optional TO-DO : evenement = var de classe
class Arene:

	def __init__(self, nb_tours_max):
		self.personnages = list()
		self.evenements = list()
		self.event_courant = None
		self.nb_tours_max = nb_tours_max
		self.nb_tours = 0

	def ajouter_personnage(self, perso: Personnage):
		# Ajoute un personnage à l'arène
		self.personnages.append(perso)

	def ajouter_evenement(self, evenement: Evenement):
		# Ajoute un évènement à l'arène
		self.evenements.append(evenement)

	def personnage_aleatoire(self):
		# Renvoie un personnage aléatoire de l'arène
		return random.choice(self.personnages)

	def selectionner_evenement(self):
		# Sélectionne un événement aléatoire parmi la liste des événements
		# disponibles dans l'arène
		event = random.choice(self.evenements)
		self.event_courant = event
		# et le définit comme événement courant
		return event
		
	def appliquer_evenement(self):
		# applique l'événement courant à tous les personnages de l'arène
		for perso in self.personnages:
			self.event_courant.appliquer(perso)

	def tour(self):
		# Applique l'événement courant, puis
		self.selectionner_evenement()
		self.appliquer_evenement()
		# choisit un personnage et le fait agir sur un autre personnage
		perso1 = self.personnage_aleatoire()
		perso2 = self.personnage_aleatoire()
		while (perso1 == perso2): # Pour éviter d'avoir le même personnage
			perso1 = self.personnage_aleatoire()
			perso2 = self.personnage_aleatoire()
		perso1.attaquer(perso2)
		print(self.event_courant.nom, perso1, perso2)

	def gagnant(self):
	# S'il ne reste qu'un personnage vivant dans l'arene, renvoie ce personnage,
	# sinon renvoie None
		if (len(self.personnages) == 1):
			return self.personnages[0]
		else:
			return None
		
	def combat(self):
		# Tant qu'un gagnant n'est pas désigné
		# ou que le nombre maximal de tours n'est pas atteint,
		# lance un nouveau tour.
		while self.gagnant() is None and self.nb_tours < self.nb_tours_max:
			print(f"{self.nb_tours=}")
			self.tour()
			self.nb_tours += 1
			print("\n")
			
