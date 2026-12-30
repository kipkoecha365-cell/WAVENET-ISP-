
import bcrypt

def hash_password(password):
    if not isinstance(password, str) or len(password) < 10:
        raise ValueError("Password must contain at least 10 characters")

    password_bytes = password.encode("utf-8")

    salt = bcrypt.gensalt()

    hashed = bcrypt.hashpw(password_bytes, salt)

    return hashed.decode("utf-8")

def verify_password(password, hashed_password):
    try:

        return bcrypt.checkpw(
            password.encode("utf-8"),
            hashed_password.encode("utf-8")
        )

    except (ValueError, TypeError, AttributeError):
        return False