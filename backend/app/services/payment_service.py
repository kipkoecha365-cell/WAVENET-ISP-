
from uuid import uuid4

from backend.app.database.operations import (
    fetch_all,
    fetch_one, 
    execute_query
)

def simulate_payment(customer_id, amount, method="SIMULATED_MPESA"):

    if amount <= 0:
        raise ValueError("Pyment amount must be positive")

    allowed_methods = {
        "SIMULATED_MPESA",
        "CASH",
        "BANK"
    }

    if method not in allowed_methods:
        raise ValueError("Unsupported payment method")

    customer = fetch_one(
        "SELECT id FROM customers WHERE id=%s",
        (customer_id,)
    )

    if not customer:
        raise LookupError("Customer does not exist")

    reference = "SIM-" + uuid4().hex[:12].upper()

    payment_id =execute_query(
        """
        INSERT INTO payments (
            customer_id,
            reference,
            amount,
            method,
            status,
            paid_at
        )
        VALUES (%s, %s, %s, %s, 'SUCCESS', NOW())
        """,
        (
            customer_id,
            reference,
            amount,
            method
        )
    )

    return {
        "payment_id": payment_id,
        "reference": reference,
        "amount": amount,
        "status": "SUCCESS",
        "simulator": True
    }

def get_customer_payments(customer_id):
    return fetch_all(
        """
        SELECT *
        FROM payments
        WHERE customer_id=%s
        ORDER BY id DESC
        """,
        (customer_id,)
    )

def get_all_payments():
    return fetch_all(
        """
        SELECT
            p.id,
            p.reference,
            p.amount,
            p.method,
            p.status,
            p.paid_at,
            c.customer_code,
            c.full_name
        FROM payments p
        JOIN customers c ON c.id=p.customer_id
        ORDER BY p.id DESC
        """
    )