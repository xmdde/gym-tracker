from datetime import date
from .constants import MENU

class CLInterface:
    def __init__(self, db, exercises):
        self.db = db
        self.exercises = exercises

    def menu(self):
        print(MENU)

        while True:
            choice = input(">> ")
        
            match choice:
                case "menu":
                    print(MENU)
                case "1":
                    self.show_exercises()
                case "2":
                    self.add_training()
                case "3":
                    self.add_exercise()
                case cmd if cmd in ["0", "exit"]:
                    return

    def show_exercises(self):
        rows = self.exercises.list()
        for row in rows:
            print(f"[{row['shortcut']}] {row['name']}")
        print()

    def add_training(self):
        """ """

    def add_exercise(self):
        name: str = input("Name: ")
        shortcut: str = input("Shortcut: ")
        self.exercises.add(name, shortcut)