import bcrypt

def hash_password(password: str) -> str:
    """
    Hashes a plain text password using bcrypt.
    Converts inputs to bytes and decodes the result to a UTF-8 string for DB storage.
    """
    password_bytes = password.encode('utf-8')
    # Generate salt and hash the password
    salt = bcrypt.gensalt()
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)
    return hashed_bytes.decode('utf-8')

def verify_password(password: str, hashed_password: str) -> bool:
    """
    Verifies a plain text password against a stored bcrypt hash.
    Safely encodes strings to bytes for verification.
    """
    try:
        password_bytes = password.encode('utf-8')
        hashed_bytes = hashed_password.encode('utf-8')
        return bcrypt.checkpw(password_bytes, hashed_bytes)
    except Exception:
        # Handle cases where hashing/encoding fails or formats are invalid
        return False
