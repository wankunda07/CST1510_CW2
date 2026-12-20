"""
db.py - Week 10: how the rest of the project connects to the database.
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "DATA" / "app.db"

def connect_database(db_path=DB_PATH):
    """Connect to the SQLite database."""
    
    path = Path(db_path)
    
    path.parent.mkdir(parents=True, exist_ok=True)
    
    conn = sqlite3.connect(str(path))

    return conn
    