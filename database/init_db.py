import os
import sqlite3
import sys

# Ensure project root is in python path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import Config

def init_db():
    """Initializes the database and creates the users table."""
    # Ensure the directory for the database file exists
    db_dir = os.path.dirname(Config.DATABASE_PATH)
    if not os.path.exists(db_dir):
        os.makedirs(db_dir)
        print(f"Created database directory at: {db_dir}")

    # Connect to database (creates file if it doesn't exist)
    conn = sqlite3.connect(Config.DATABASE_PATH)
    cursor = conn.cursor()

    # Create Users table with parameterized schema structure
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')

    # Commit changes and close connection
    conn.commit()
    conn.close()
    print("Database 'database.db' and 'users' table initialized successfully.")

if __name__ == '__main__':
    init_db()
