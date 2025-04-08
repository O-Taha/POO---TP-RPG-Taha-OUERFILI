import random
from tp1.personnage import *
from main_tp2 import *
import tkinter as tk

class Application(tk.Tk):
	
	classes : set[type(Personnage)] = all_subclasses(Personnage)

	@classmethod
	def obtenir_personnage(cls, equipe : Equipe, nom: str):
		for p in equipe.membres:
			if p.nom == nom:
				return p
		print("Le personnage n'existe pas")
		raise IndexError
	
	def __init__(self):
		tk.Tk.__init__(self)
		self.initialiser_equipes()
		self.initialiser_fenetre()

	def initialiser_equipes(self):
		self.equipe1 = Equipe()
		self.equipe2 = Equipe()
		# Pour chaque classe : 
			# 2 fois (Pour chaque équipe)
				# Créer un nombre fixe de persos
				# Les ajouter à une équipe
		for cls in Application.classes:
			self.equipe1.ajouter(cls())
			self.equipe2.ajouter(cls())

	def majSelect(self, event):
		listbox = event.widget
		print(listbox)
		nom_perso = listbox.get(listbox.curselection())
		if listbox is self.listbox1:
			self.perso_select1.set(f"{Application.obtenir_personnage(self.equipe1, nom_perso)}")
		else:
			self.perso_select2.set(f"{Application.obtenir_personnage(self.equipe2, nom_perso)}")

	def attaque(self, event): #TODO
		nom_perso1 = self.listbox1.get(self.listbox1.curselection())
		nom_perso2 = self.listbox2.get(self.listbox2.curselection())
		
		p1 = Application.obtenir_personnage(self.equipe1, nom_perso1)
		p2 = Application.obtenir_personnage(self.equipe2, nom_perso2)
		
		if hasattr(p1, "attaquer"):
			p1.attaquer(p2)
		elif hasattr(p2, "attaquer"):
			p2.attaquer(p1)
		else:
			raise TypeError("Aucun des 2 personnages ne peut attaquer...")
	
	def initialiser_fenetre(self):
		# Création de la listbox gauche
		self.listbox1 = tk.Listbox(self, exportselection = False)
		self.listbox1.grid(row = 0, column = 0)
		for p in self.equipe1.membres:
			self.listbox1.insert(1,f"{p.nom}")

		# Initialisation du champ gauche
		self.perso_select1 = tk.StringVar()
		nom_premier_perso1 = self.listbox1.get(0)
		self.perso_select1.set(f"{Application.obtenir_personnage(self.equipe1, nom_premier_perso1)}")
		self.label1 = tk.Label(self, textvariable = self.perso_select1, justify = "left")
		self.label1.grid(row = 1)

		self.listbox1.bind("<<ListboxSelect>>", self.majSelect)
		# L'argument event de la fonction lambda a été déduit de : https://stackoverflow.com/questions/7299955/tkinter-binding-a-function-with-arguments-to-a-widget
		
		########################################

		# Création de la listbox droite
		self.listbox2 = tk.Listbox(self, exportselection = False)
		self.listbox2.grid(row = 0, column = 4)
		for p in self.equipe2.membres:
			self.listbox2.insert(1,f"{p.nom}")

		# Initialisation du champ droit
		self.perso_select2 = tk.StringVar()
		nom_premier_perso2 = self.listbox2.get(0)
		self.perso_select2.set(f"{Application.obtenir_personnage(self.equipe2, nom_premier_perso2)}")
		self.label2 = tk.Label(self, textvariable = self.perso_select2, justify = "left")
		self.label2.grid(row = 1, column = 4)

		self.listbox2.bind("<<ListboxSelect>>", self.majSelect)
		# L'argument event de la fonction lambda a été déduit de : https://stackoverflow.com/questions/7299955/tkinter-binding-a-function-with-arguments-to-a-widget

		#########################################

		self.buttonAtk 	= tk.Button(self, relief = "groove", text = "Attaquer", bd =1)
		self.buttonAtk.bind("<Button-1>", self.attaque)
		self.buttonSoin = tk.Button(self, relief = "groove", text = "Soigner", bd =1)

		self.buttonAtk.grid(row = 0, column = 2)
		self.buttonSoin.grid(row = 0, column = 3)




if __name__ == "__main__":
	app = Application()
	app.title("Pocket Blade Clash!")
	app.mainloop()