from arene import *
from personnage import *
from evenement import *
import tkinter as tk

class Application(tk.Tk):
	def __init__(self):
		tk.Tk.__init__(self)
		self.init_arene()
		self.creer_widgets()

	def init_arene(self):
		self.arene = Arene(200)

		# instanciation d’au moins 4 Personnage différents et ajout à l’Arene ;
		for i in range(4):
			perso = Personnage(100, str(i))
			self.arene.ajouter_personnage(perso)

		# instanciation des différents Evenement et ajout à l’Arene ;
		incendie = Incendie()
		self.arene.ajouter_evenement(incendie)
		soin = Soin()
		self.arene.ajouter_evenement(soin)
		esquive = Esquive()
		self.arene.ajouter_evenement(esquive)

		self.arene.selectionner_evenement()

	def creer_widgets(self):	
		self.perso_label1 = tk.StringVar()
		self.perso_label1.set(f"{self.arene.personnages[0]}")
		self.label1 = tk.Label(self, width=30, height=7, font=("Helvetica", 14), textvariable=self.perso_label1, justify="left")
		self.label1.grid(row=0, column=0)

		self.perso_label2 = tk.StringVar()
		self.perso_label2.set(f"{self.arene.personnages[1]}")
		self.label2 = tk.Label(self, width=30, height=7, font=("Helvetica", 14), textvariable=self.perso_label2, justify="left")
		self.label2.grid(row=0, column=1)

		self.perso_label3 = tk.StringVar()
		self.perso_label3.set(f"{self.arene.personnages[2]}")
		self.label3 = tk.Label(self, width=30, height=7, font=("Helvetica", 14), textvariable=self.perso_label3, justify="left")
		self.label3.grid(row=1, column=0)

		self.perso_label4 = tk.StringVar()
		self.perso_label4.set(f"{self.arene.personnages[3]}")
		self.label4 = tk.Label(self, width=30, height=7, font=("Helvetica", 14), textvariable=self.perso_label4, justify="left")
		self.label4.grid(row=1, column=1)

		self.b_tour = tk.Button(self, text="Tour !", command=self.faire_tour)
		self.b_tour.grid(row=0, column=2)

	def maj_labels(self):
		self.perso_label1.set(f"{self.arene.personnages[0]}")
		self.perso_label2.set(f"{self.arene.personnages[1]}")
		self.perso_label3.set(f"{self.arene.personnages[2]}")
		self.perso_label4.set(f"{self.arene.personnages[3]}")

	def faire_tour(self):
		self.arene.tour()
		self.maj_labels()


if __name__ == "__main__":
	app = Application()
	app.title("Interface CCTP")
	app.mainloop()
