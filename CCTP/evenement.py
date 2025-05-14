import random
import math
from typing import Optional

class Evenement:

	def __init__(self, event):
		self.event = event

	def appliquer(self, perso: Personnage):
		# Applique l'événement à la cible
		return NotImplementedError
		
class Incendie(Evenement):

	def __init__(self):
		Evenement.__init__(self, "Incendie")
		self.dommages = -10

	def appliquer(self, perso: Personnage)
		perso.ajouter_pv(self.dommages)
		
class Soin(Evenement):

	def __init__(self):
		Evenement.__init__(self, "Incendie")
		self.dommages = -10

	def appliquer(self, perso: Personnage)
		perso.ajouter_pv(self.dommages)
		