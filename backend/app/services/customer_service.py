
from uuid import uuid4

from backend.app.database.operations import (
    fetch_all,
    fetch_one,
    execute_query
)

def generate_customer_code():
    return "WV-" + uuid4().hex[:8].upper()

def register_customer(data):
    customer_code = generate_customer_code()

    customer_id = execute_query(
        """
        INSERT INTO customers (
            customer_code,
            full_name,
            email,
            phone,
            service_address
        )
        VALUES (%s, %s, %s, %s, %s)
        """,
        (
            customer_code,
            data.full_name,
            data.email,
            data.phone,
            data.service_address

        )
    )

    return fetch_one(
        """
        SELECT
            id,
            customer_code,
            full_name,
            email,
            phone,
            service_address,
            status,
        
        FROM customers
        WHERE id = %s

        """,
        (customer_id,)
    )

def get_all_customers():
    return fetch_all(
        """
        SELECT
            id,
            customer_code,
            full_name,
            email,
            phone,
            service_address,
            status,
            created_at
        FROM customers
        ORDER BY id DESC
        """
    )

def get_customer(customer_id):
    return fetch_one(
        """
        SELECT *
        FROM customers
        WHERE id = %s
        """,
        (customer_id,)
    )

def update_customer_status(customer_id, status):
    allowed_statuses = {
        "ACTIVE",
        "INACTIVE",
        "SUSPENDED"
    }

    if status not in allowed_statuses:
        raise ValueError("Invalid customer status")

    execute_query(
        """
        UPDATE customers
        SET status = %s
        WHERE id = %s
        """,
        (status, customer_id)
    )

    return get_customer(customer_id)

def delete_customer(customer_id):
    execute_query(
        """
        DELETE FROM customers
        WHERE id = %s
        """,
        (customer_id,)
    )
    return True
