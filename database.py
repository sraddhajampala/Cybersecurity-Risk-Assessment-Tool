import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "risks.db"


def initialize_database():
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS assessments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                asset TEXT NOT NULL,
                threat TEXT NOT NULL,
                likelihood INTEGER NOT NULL,
                impact INTEGER NOT NULL,
                score INTEGER NOT NULL,
                severity TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_assessment(asset, threat, likelihood, impact, score, severity):
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            INSERT INTO assessments
            (asset, threat, likelihood, impact, score, severity)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (asset, threat, likelihood, impact, score, severity))


def get_assessments():
    with sqlite3.connect(DB_PATH) as connection:
        connection.row_factory = sqlite3.Row
        return connection.execute("""
            SELECT * FROM assessments
            ORDER BY score DESC, id ASC
        """).fetchall()
        
        
def get_assessment(assessment_id):
    with sqlite3.connect(DB_PATH) as connection:
        connection.row_factory = sqlite3.Row

        return connection.execute(
            "SELECT * FROM assessments WHERE id = ?",
            (assessment_id,)
        ).fetchone()


def update_assessment(assessment_id, asset, threat,
                      likelihood, impact, score, severity):

    with sqlite3.connect(DB_PATH) as connection:
        cursor = connection.execute("""
            UPDATE assessments
            SET asset = ?,
                threat = ?,
                likelihood = ?,
                impact = ?,
                score = ?,
                severity = ?
            WHERE id = ?
        """, (asset, threat, likelihood, impact,
              score, severity, assessment_id))

        return cursor.rowcount > 0


def delete_assessment(assessment_id):
    with sqlite3.connect(DB_PATH) as connection:
        cursor = connection.execute(
            "DELETE FROM assessments WHERE id = ?",
            (assessment_id,)
        )

        return cursor.rowcount > 0        