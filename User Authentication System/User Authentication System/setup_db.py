"""Creates an empty DETAIL.db with the table that projectapollo1.py expects.
Run this ONCE before starting the app:  python setup_db.py
"""
import sqlite3

conn = sqlite3.connect("DETAIL.db")
conn.execute(
    "CREATE TABLE IF NOT EXISTS DATA_EMPLOYEE "
    "(USERNAME, DATA OF BIRTH, EMAILID, PASSWORD)"
)
conn.commit()
conn.close()
print("DETAIL.db is ready.")
