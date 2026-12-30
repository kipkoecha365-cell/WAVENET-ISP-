
from backend.app.database.operations import (
    execute_query,
    fetch_one
)

from backend.app.core.security import (
    hash_password,
    verify_password
)

def register_user(username, password, role="CUSTOMER"):
    allowed_roles = {
        "SUPER_ADMIN",
        "ADMIN",
        "STAFF",
        "CUSTOMER"
    }

    if role not in allowed_roles:
        raise ValueError("Invalid user role")

    if not username or len(username.strip()) < 3:
        raise ValueError("Username must contain at leat 3 characters")

    password_hash = hash_password(password)

    user_id = execute_query(
        """
        INSERT INTO users (
            username,
            password_hash,
            role
        )
        """,
        (
            username.strip(),
            password_hash,
            role
        )
    )

    return user_id

def authenticate_user(username, password):
    user = fetch_one(
        """
        SELECT id, username, password_hash, role, is_active
        FROM users
        WHERE username = %s
        """,
        (username,)
    )
    if not user:
        return None

    if not user["is_active"]:
        return None

    if not verify_password(
        password,
        user["password_hash"]
    ):
        return None

    return {
        "id": user["id"],
        "username": user["username"],
        "role": user["role"]
    }
