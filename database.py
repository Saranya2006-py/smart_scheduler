import sqlite3

def init_db():
    conn = sqlite3.connect("scheduler.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS runs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        algorithm TEXT,
        avg_waiting REAL,
        avg_turnaround REAL
    )
    """)
    conn.commit()
    conn.close()

def save_run(algo, metrics):
    conn = sqlite3.connect("scheduler.db")
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO runs (algorithm, avg_waiting, avg_turnaround)
    VALUES (?, ?, ?)
    """, (algo, metrics["avg_waiting"], metrics["avg_turnaround"]))
    conn.commit()
    conn.close()