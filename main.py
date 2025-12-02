from app.db import Database
from app.cli import CLInterface
from app.models import Exercise, Workout, WorkoutSet

def main():
    db = Database()
    exercises = Exercise(db)

    cli = CLInterface(db, exercises)
    cli.menu()

if __name__ == "__main__":
    main()