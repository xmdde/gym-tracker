class Exercise:
    def __init__(self, db):
        self.db = db

    def add(self, name: str, shortcut: str):
        try:
            self.db.execute(
                "INSERT INTO exercises (name, shortcut) VALUES (?, ?)",
                (name, shortcut.lower())
            )
            print(f"Added: {name} ({shortcut})")
        except Exception:
            print("[ERR] Existing exercise shortcut!")

    def list(self):
        return self.db.query("SELECT * FROM exercises ORDER BY shortcut")

    def get_by_shortcut(self, shortcut: str):
        rows = self.db.query(
            "SELECT * FROM exercises WHERE shortcut = ?",
            (shortcut.lower())
        )
        return rows[0] if rows else None


class Workout:
    def __init__(self, db):
        self.db = db

    def add(self, date, notes: str):
        c = self.db.execute(
            "INSERT INTO workouts (date, notes) VALUES (?, ?)",
            (date, notes)
        )
        return c.lastrowid

    def list(self):
        return self.db.query("SELECT * FROM workouts ORDER BY date DESC")


class WorkoutSet:
    def __init__(self, db):
        self.db = db

    def add(self, workout_id: int, exercise_id: int, set_num: int, reps: int, weight: float):
        self.db.execute("""
            INSERT INTO sets (workout_id, exercise_id, set_num, reps, weight)
            VALUES (?, ?, ?, ?, ?)
        """, (workout_id, exercise_id, set_num, reps, weight))

    def list_for(self, workout_id: int):
        return self.db.query("""
        SELECT s.*, e.name, e.shortcut
        FROM sets s
        JOIN exercises e ON s.exercise_id = e.id
        WHERE workout_id = ?
        ORDER BY e.shortcut, set_num
        """, (workout_id,))
