import random
from tp1.personnage import *
from main_tp2 import *
import tkinter as tk
from tkinter import messagebox

class Application(tk.Tk):
	
	classes : set[type(Personnage)] = all_subclasses(Personnage)

	@classmethod
	def obtenir_personnage(cls, equipe : Equipe, nom: str):
		for p in equipe.membres:
			if p.nom == nom:
				return p
		print("Le personnage n'existe pas")
	
	def __init__(self):
		tk.Tk.__init__(self)
		self.attributes('-topmost',True)
		self.bg = tk.PhotoImage(file = "/home/taha/Documents/Lien vers S6/POO/poo-tp-taha-ouerfili/Pocket_Blade_Clash_BG.png")
		self.imageframe = tk.Label(self, image = self.bg)
		self.imageframe.place(x=0, y=0, relwidth=1, relheight=1)
		self.initialiser_equipes()
		self.initialiser_fenetre()
		self.geometry("1070x400+100+100") 
		self.update()
		self.mode_soin = False
		self.duo_soin = list()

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

	def majSelect(self, event = None): 	# maj = mise à jour
		if event is None:	# Cas où on appelle depuis la méthode d'un bouton (attaque(), soigne())
			if self.listbox1.size() != 0: 
				try:			# 2 clauses try au lieu d'une pour passer au 1er élément (par défaut) 
								# uniquement au sein de la listbox ayant subit une suppression
								# Pas les deux en même temps
					self.perso_label1.set(f"{Application.obtenir_personnage(self.equipe1, self.listbox1.get(self.listbox1.curselection()))}")
				except:
						self.perso_label1.set(f"{Application.obtenir_personnage(self.equipe1, self.listbox1.get(0))}")
			if self.listbox2.size() != 0: 
				try:
					self.perso_label2.set(f"{Application.obtenir_personnage(self.equipe2, self.listbox2.get(self.listbox2.curselection()))}")
				except:
					self.perso_label2.set(f"{Application.obtenir_personnage(self.equipe2, self.listbox2.get(0))}")
		
		else:				# Cas où on appelle grâce à <<ListboxSelect>>
			listbox = event.widget
			if listbox.size() != 0: 
				try:
					nom_perso = listbox.get(listbox.curselection())
				except:	# Si rien n'est sélectionné, sélectionner le 1er élément par défaut
					self.listbox1.select_set(0)		
					nom_perso = listbox.get(listbox.curselection())

				if listbox is self.listbox1: # Actualisation des labels
					self.perso_label1.set(f"{Application.obtenir_personnage(self.equipe1, nom_perso)}")
					
					if self.mode_soin == True:
						if len(self.duo_soin) < 2:
								self.duo_soin.append(Application.obtenir_personnage(self.equipe1, listbox.get(listbox.curselection())))
						if len(self.duo_soin) == 2: # Pas de else car sinon, on exécute le 1er if,
													# puis on ne soigne pas immédiatement, même si on a bien les 2 persos
							self.soigne(None)
				else:
					self.perso_label2.set(f"{Application.obtenir_personnage(self.equipe2, nom_perso)}")

					if self.mode_soin == True:
						if len(self.duo_soin) < 2:
								self.duo_soin.append(Application.obtenir_personnage(self.equipe2, listbox.get(listbox.curselection())))
						if len(self.duo_soin) == 2:
							self.soigne(None)

	def tuer(self, p: Personnage):
		if p in self.equipe1.membres:
			self.listbox1.delete(self.listbox1.curselection())
		else:
			self.listbox2.delete(self.listbox2.curselection())
		del(p)

	def attaque(self, event):
		morts = set()		# Pour éviter les doublons des messages de mort chez le martyr 
							# qui peut mourir de ses propres mains et d'une attaque à la fois
		try:
			nom_perso1 = self.listbox1.get(self.listbox1.curselection())
			nom_perso2 = self.listbox2.get(self.listbox2.curselection())
		except tk.TclError as e:
			tk.messagebox.showerror(message = "Veuillez d'abord sélectionner un personnage !")
		else:
			p1 = Application.obtenir_personnage(self.equipe1, nom_perso1)
			p2 = Application.obtenir_personnage(self.equipe2, nom_perso2)
			if hasattr(p1, "attaquer") and hasattr(p2, "attaquer"):
				# Comme les paladin n'échouent jamais dans leur action : on doit faire 2 clauses try/except,
				# pour ne pas interrompre une potentielle attaque de paladin
				try:	
					p1.attaquer(p2)
				except FailedActionException as f:	
					tk.messagebox.showinfo(message = f)
					# Ici, FailedActionException ne sert pas à grand chose
					# et mène à beaucoup de code dupliqué mais on pourrait
					# imaginer un handling plus spécifique et varié dans un
					# jeu plus complexe
				except DeathException as d:
					morts.add(str(d))
					tk.messagebox.showinfo(message = d)

				try:
					p2.attaquer(p1)
				except FailedActionException as f:
					tk.messagebox.showinfo(message = f)
				except DeathException as d:
					if str(d) not in morts:
						tk.messagebox.showinfo(message = d)

				if p2.pv == 0:
					self.tuer(p2)
				if p1.pv == 0:
					self.tuer(p1)
			elif hasattr(p1, "attaquer"):
				if hasattr(p2, "soigner") and p2.pv < 50 and not(random.randint(0, 2)):
					# 1 chance sur 3
					# Pas besoin de FailedActionException : auto-soin donc distance = 0
					try:
						p2.soigner(p2)
					except HealedException:
						pass
				try:
					p1.attaquer(p2)
				except FailedActionException as f:
					tk.messagebox.showinfo(message = f)
				except DeathException as d:
					tk.messagebox.showinfo(message = d)
				if p2.pv == 0:
					self.tuer(p2)
			elif hasattr(p2, "attaquer"):
				if hasattr(p1, "soigner") and p1.pv < 50 and not(random.randint(0, 2)):
					# Pas besoin de FailedActionException : auto-soin donc distance = 0
					try:
						p1.soigner(p1)
					except HealedException:
						pass
				try:
					p2.attaquer(p1)
				except FailedActionException as f:
					tk.messagebox.showinfo(message = f)
				except DeathException as d:
					tk.messagebox.showinfo(message = d)
				if p1.pv == 0:
					self.tuer(p1)
			else:
				tk.messagebox.showwarning(message = "Aucun des 2 personnages ne peut attaquer...")
			print(p1, p2)
			morts.clear()
			self.majSelect(None)

	def soigne(self, event):
		# Comme la sélection multiple apporte trop de problèmes, voici l'algo :
		# Après avoir cliqué sur soigner, on passe en mode soin : 
			# self.config(cursor="hand2"), self.mode_soin = True
		# Si on clique sur 2 personnages, on les met en mémoire
			# A la fin de majSelect, si mode_soin:
										# si taille de duo_soin < 2
											# ajouter sélection à self.duo_soin
										# sinon
											# appel à self.soigne
		# puis même algo que l'attaque mais avec soin
		self.config(cursor="heart")
		self.mode_soin = True
		print(self.duo_soin, len(self.duo_soin))
		if len(self.duo_soin) < 2:
			tk.messagebox.showinfo(message = "Sélectionnez le soigneur et le soigné.")
		else:
			p1 = self.duo_soin[0]
			p2 = self.duo_soin[1]
			# ATTENTION : EVITER LE DOUBLE HEAL SI LE PERSO S'AUTO-SOIGNE
			if hasattr(p1, "soigner") and hasattr(p2, "soigner") and p1 is not p2:
				try:
					p1.soigner(p2)
				except FailedActionException as f:
					tk.messagebox.showinfo(message = f)
				except HealedException as h:
					tk.messagebox.showinfo(message = h)
				try:
					p2.soigner(p1)
				except FailedActionException as f:
					tk.messagebox.showinfo(message = f)
				except HealedException as h:
					tk.messagebox.showinfo(message = h)
			elif hasattr(p1, "soigner"):
				try:
					p1.soigner(p2)
				except FailedActionException as f:
					tk.messagebox.showinfo(message = f)
				except HealedException as h:
					tk.messagebox.showinfo(message = h)
			elif hasattr(p2, "soigner"):
				try:
					p2.soigner(p1)
				except FailedActionException as f:
					tk.messagebox.showinfo(message = f)
				except HealedException as h:
					tk.messagebox.showinfo(message = h)
			else:
				tk.messagebox.showwarning(message = "Aucun des 2 personnages ne peut soigner...")
			print(p1, p2)
			self.mode_soin = False
			self.config(cursor="arrow")
			self.duo_soin.clear()
			self.majSelect(None)
	
	def initialiser_fenetre(self):
		self.ui = tk.Frame(self, relief = "raised", bd = 10)	#Permet de centrer l'interface dans la fenêtre
		# Création de la listbox gauche		# Méthode initiale
											# for p in self.equipe1.membres:
											# 	self.listbox1.insert(tk.END,f"{p.nom}")
		self.liste1 = tk.StringVar()
		self.liste1.set([p.nom for p in self.equipe1.membres])
		self.listbox1 = tk.Listbox(self.ui, height = 6, font=("Helvetica", 16, "bold"), justify = "center", exportselection = False, listvariable=self.liste1, bd = 5, cursor = "gumby")
		self.listbox1.grid(row = 0, column = 0, pady = 30)

		# Initialisation du champ gauche
		self.perso_label1 = tk.StringVar()
		self.listbox1.select_set(0)
		self.perso_label1.set(f"{Application.obtenir_personnage(self.equipe1, self.listbox1.get(self.listbox1.curselection()))}")
		self.label1 = tk.Label(self.ui, width = 30, height = 7, font=("Helvetica", 14), textvariable = self.perso_label1, justify = "left")
		self.label1.grid(row = 1)

		self.listbox1.bind("<<ListboxSelect>>", self.majSelect)
		# L'argument event de la fonction a été déduit de : 
		# https://stackoverflow.com/questions/7299955/tkinter-binding-a-function-with-arguments-to-a-widget
		
		########################################

		# Création de la listbox droite
		self.liste2 = tk.StringVar()
		self.liste2.set([p.nom for p in self.equipe2.membres])
		self.listbox2 = tk.Listbox(self.ui, height = 6, font=("Helvetica", 16, "bold"), justify = "center", exportselection = False, listvariable=self.liste2, bd = 5, cursor = "gumby")
		self.listbox2.grid(row = 0, column = 4)

		# Initialisation du champ droit
		self.perso_label2 = tk.StringVar()
		self.listbox2.select_set(0)
		self.perso_label2.set(f"{Application.obtenir_personnage(self.equipe2, self.listbox2.get(self.listbox2.curselection()))}")
		self.label2 = tk.Label(self.ui, width = 30, height = 7, font=("Helvetica", 14), textvariable = self.perso_label2, justify = "left")
		self.label2.grid(row = 1, column = 4)

		self.listbox2.bind("<<ListboxSelect>>", self.majSelect)

		#########################################

		# Création des boutons
		self.buttonAtk 	= tk.Button(self.ui, relief = "groove", text = "Attaquer", bd =1, cursor = "target")
		self.buttonAtk.bind("<Button-1>", self.attaque)
		self.buttonSoin = tk.Button(self.ui, relief = "groove", text = "Soigner", bd =1, cursor = "heart")
		self.buttonSoin.bind("<Button-1>", self.soigne)

		self.buttonAtk.grid(row = 0, column = 2)
		self.buttonSoin.grid(row = 0, column = 3)
		
		self.ui.pack(expand = 1)


if __name__ == "__main__":
	app = Application()
	app.title("Pocket Blade Clash!")
	app.mainloop()