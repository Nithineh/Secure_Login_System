import re

def validate_registration(username, email, password, confirm_password):
    """
    Validates user registration details.
    Returns a tuple: (is_valid: bool, error_message: str or None)
    """
    # Check empty fields
    if not username or not username.strip():
        return False, "Username cannot be empty."
    
    if not email or not email.strip():
        return False, "Email cannot be empty."
        
    # Basic email format validation using regex
    email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(email_regex, email):
        return False, "Invalid email address format."
    
    if not password:
        return False, "Password cannot be empty."
        
    # Check minimum password length
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
        
    # Check if passwords match
    if password != confirm_password:
        return False, "Passwords do not match."
        
    return True, None

def validate_login(username, password):
    """
    Validates user login details.
    Returns a tuple: (is_valid: bool, error_message: str or None)
    """
    if not username or not username.strip():
        return False, "Username is required."
    
    if not password:
        return False, "Password is required."
        
    return True, None
