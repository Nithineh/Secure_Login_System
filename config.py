import os

# Base directory of the application
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    """Configuration class for Secure Login System."""
    # Secret key for session signing and Flask security
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-12345-change-me'
    
    # Absolute path to the SQLite database
    DATABASE_PATH = os.path.join(BASE_DIR, 'database', 'database.db')
