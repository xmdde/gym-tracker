from datetime import date
from .constants import MENU

class CLInterface:
    def __init__(self, db):
        self.db = db

    def menu(self):
        while True:
            print(MENU)

            choice = input(">> ")
        
            match choice:
                case "1":
                    self.show_exercises()
                case "2":
                    self.add_training()
                case "0":
                    return
                
    def show_exercises(self):
        """ """

    def add_training(self):
        """ """