import random
import math
from typing import Optional
from personnage import *

class Evenement:

	def __init__(self, event):
		self._nom = event

	def appliquer(self, perso: Personnage):
		# Applique l'événement à la cible
		return NotImplementedError

	@property
	def nom(self):
		return self._nom
		
class Incendie(Evenement):

	def __init__(self):
		Evenement.__init__(self, "Incendie")
		self._dommages = -10

	def appliquer(self, perso: Personnage):
		try:
			perso.ajouter_pv(self._dommages)
		except DeathException as d:
			del perso

		
class Soin(Evenement):

	def __init__(self):
		Evenement.__init__(self, "Soin")
		self._soins = 10

	def appliquer(self, perso: Personnage):
		perso.ajouter_pv(self._soins)
		if perso.pv > perso.pv_max:
			perso.pv = perso.pv_max # On exploite simplement les setters/getters pour plus de
									# concision
		
class Esquive(Evenement):

	def __init__(self):
		Evenement.__init__(self, "Esquive")
		self._dist = 2

	def appliquer(self, perso: Personnage):
		perso.bouger(self._dist, self._dist)