
from backend.app.database.connection import get_connection

def fetch_all(query, params=()):
    connection = get_connection()

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query, params)
        return cursor.fetchall()

    finally:
        if cursor:
            cursor.close()

        connection.close()

def fetch_one(query, params=()):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query, params)
        return cursor.fetchone()

    finally:

        if cursor:
            cursor.close()

        connection.close()

def execute_query(query,params=()):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()
        cursor.execute(query, params)
        connection.commit()

        return cursor.lastrowid
    except Exception:

        connection.rollback()
        raise

    finally:

        if cursor:
            cursor.close()

        connection.close()
    