import sqlite3
import datetime
from datetime import date

def create_table():
    conn = sqlite3.connect("water_tracker.db")
    c = conn.cursor()
    c.execute("""
              CREATE TABLE IF NOT EXISTS water_intake(
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id TEXT,
                  intake_ml INTEGER,
                  date TEXT
              )
              """)
    conn.commit()
    conn.close()
    
def log_intake(user_id,intake_ml):
    conn = sqlite3.connect("water_tracker.db")
    c = conn.cursor()
    today_date = date.today().isoformat()
    c.execute("INSERT INTO water_intake(user_id,intake_ml,date) VALUES(?,?,?)",(user_id,intake_ml,today_date))
    conn.commit()
    c.close()

def get_history_intake(user_id):
    conn = sqlite3.connect("water_tracker.db")
    c = conn.cursor()
    c.execute("SELECT intake_ml,date FROM water_intake WHERE user_id = ?",(user_id,))
    records = c.fetchall()
    conn.close()
    return records

def get_today_total_intake(user_id):
    conn = sqlite3.connect("water_tracker.db")
    c = conn.cursor()
    today_date = date.today().isoformat()
    c.execute(
        "SELECT SUM(intake_ml) FROM water_intake WHERE user_id = ? AND date = ?",
        (user_id, today_date)
    )
    todays_total_intake_ml = c.fetchone()[0]
    conn.close()
    return todays_total_intake_ml if todays_total_intake_ml is not None else 0


create_table()