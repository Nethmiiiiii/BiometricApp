import hashlib
import logging
from database import log_event

# Configure logging
logging.basicConfig(filename='data/app.log', level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

def hash_password(password):
    """Hash a password using SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()

def log_security_event(username, event):
    """Log a security event."""
    log_event(username, event)
    logging.info(f"Security event: {username} - {event}")