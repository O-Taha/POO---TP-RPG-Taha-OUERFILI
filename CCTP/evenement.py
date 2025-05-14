import random
import math
from typing import Optional

class Evenement:

	def __init__(self, event):
		self._event = event

	def appliquer(self, perso: Personnage):
		# Applique l'événement à la cible
		return NotImplementedError
		
class Incendie(Evenement):

	def __init__(self):
		Evenement.__init__(self, "Incendie")
		self._dommages = -10

	def appliquer(self, perso: Personnage):
		perso.ajouter_pv(self.dommages)

		
class Soin(Evenement):

	def __init__(self):
		Evenement.__init__(self, "Soin")
		self._soins = 10

	def appliquer(self, perso: Personnage):
		perso.ajouter_pv(self.soin)
		if perso.pv > perso.pv_max:
			perso.pv = perso.pv_max # On exploite simplement les setters/getters pour plus de
									# concision
		
class Esquive(Evenement):

	def __init__(self):
		Evenement.__init__(self, "Esquive")
		self._dist = 2

	def appliquer(self, perso: Personnage):
		perso.bouger(self.dist, self.dist)