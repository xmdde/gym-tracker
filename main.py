from app.db import Database
from app.cli import CLInterface

def main():
    db = Database()

    cli = CLInterface(db)
    cli.menu()

if __name__ == "__main__":
    main()