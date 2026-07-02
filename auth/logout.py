from flask import redirect, url_for, session, flash
from auth import auth_bp

@auth_bp.route('/logout')
def logout():
    """Logs out the user by clearing the session data."""
    # Destroy all session keys
    session.clear()
    flash("You have been logged out securely.", "info")
    return redirect(url_for('auth.login'))
