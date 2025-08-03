import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('case_logs.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS case_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_type TEXT,
            case_number TEXT,
            filing_year TEXT,
            raw_html TEXT,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

def log_case(case_type, case_number, filing_year, raw_html):
    conn = sqlite3.connect('case_logs.db')
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute('''
        INSERT INTO case_logs (case_type, case_number, filing_year, raw_html, timestamp)
        VALUES (?, ?, ?, ?, ?)
    ''', (case_type, case_number, filing_year, raw_html, timestamp))
    conn.commit()
    conn.close()
