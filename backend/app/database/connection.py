
import mysql.connector

from backend.app.core.config import settings

def get_connection():
    return mysql.connector.connect(
        host=settings.MYSQL_HOST,
        port=settings.MYSQL_PORT,
        database=settings.MYSQL_DATABASE,
        user=settings.MYSQL_USER,
        password=settings.MYSQL_PASSWORD,
        autocommit=False
    )

def test_connection():
    connection = get_connection()

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE()")
        result = cursor.fetchone()

        return result[0]
    finally:

        cursor.close()
        connection.close()