import sqlite3

DB_FILENAME = "workouts.db"

class Database:
    def __init__(self, filename: str = DB_FILENAME) -> None:
        self.filename = filename
        self.conn = sqlite3.connect(self.filename)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON;")
        self.init_db()

    def init_db(self) -> None:
        c = self.conn.cursor()

        c.execute("""
        CREATE TABLE IF NOT EXISTS exercises (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            shortcut TEXT UNIQUE NOT NULL
        );
        """)

        c.execute("""
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            notes TEXT
        );
        """)

        c.execute("""
        CREATE TABLE IF NOT EXISTS sets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            workout_id INTEGER NOT NULL,
            exercise_id INTEGER NOT NULL,
            set_num INTEGER NOT NULL,
            reps INTEGER NOT NULL,
            weight REAL,
            FOREIGN KEY (workout_id) REFERENCES workouts(id) ON DELETE CASCADE,
            FOREIGN KEY (exercise_id) REFERENCES exercises(id) ON DELETE CASCADE
        );
        """)

        self.conn.commit()

    def execute(self, query: str, params=()) -> sqlite3.Cursor:
        c = self.conn.cursor()
        c.execute(query, params)
        self.conn.commit()
        return c

    def query(self, query: str, params=()) -> list[sqlite3.Row]:
        c = self.conn.cursor()
        c.execute(query, params)
        return c.fetchall()
