import random
from tp1.personnage import *
import tkinter as tk

class Application(tk.Tk):
	def __init__(self):
		tk.Tk.__init__(self)
		self.initialiser_fenetre()

	def initialiser_fenetre(self):
		self.listbox1 = tk.Listbox(self, relief = "raised")
		self.listbox1.grid(row = 0, column = 0)
		self.listbox1.insert(1,"Perso1") 

		self.listbox2 = tk.Listbox(self, relief = "raised")
		self.listbox2.grid(row = 0, column = 4)
		self.listbox2.insert(1,"Perso1")
		print(self.children)

		self.label1 = tk.Label(self, text = "char stats 1")
		self.label1.grid(row = 1)
		
		self.label2 = tk.Label(self, text = "char stats 2")
		self.label2.grid(row = 1, column = 4)

		self.buttonAtk 	= tk.Button(self, relief = "groove", text = "Attaquer", bd =1)
		self.buttonSoin = tk.Button(self, relief = "groove", text = "Soigner", bd =1)
		self.buttonAtk.grid(row = 0, column = 2)
		self.buttonSoin.grid(row = 0, column = 3)

"""widgets Listbox, Text, Button et en
les plaçant en utilisant le layout grid"""

if __name__ == "__main__":
	app = Application()
	app.title("Pocket Blade Clash!")
	app.mainloop()