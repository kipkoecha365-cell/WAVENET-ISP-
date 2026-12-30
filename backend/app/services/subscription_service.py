
from datetime import date, timedelta
from backend.app.database.operations import (
    fetch_all,
    fetch_one,
    execute_query
)

def create_subscription(customer_id, plan_id, duration_days=30):

    if duration_days < 1:
        raise ValueError("Duration must be positive")

    customer = fetch_one(
        "SELECT id, status FROM customers WHERE id=%s",
        (customer_id,)
    )

    if not customer or customer["status"] != "ACTIVE":
        raise ValueError("Customer is not active")

    plan = fetch_one(
        "SELECT id, is_active FROM plans WHERE id=%s",
        (plan_id,)
    )   

    if not plan or not plan["is_active"]:
        raise ValueError("Internet plan is unavailable")

    start = date.today()
    end = start +  timedelta(days=duration_days)

    subscription_id = execute_query(
        """
        INSERT INTO subscriptions (
            customer_id,
            plan_id,
            start_date,
            end_date,
            status
        )
        VALUES (%s, %s, %s, %s, 'ACTIVE')
        """,
        (customer_id, plan_id, start, end)

    ) 

    return get_subscription(subscription_id)

def get_subscription(subscription_id):
    return fetch_one(
        """
        SELECT
            s.id,
            s.customer_id,
            c.full_name,
            s.plan_id,
            p.name AS plan_name,
            s.start_date,
            s.end_date,
            s.status

        FROM subscriptions s
        JOIN customers c ON c.id=s.customer_id
        JOIN plans p ON p.id=s.plan_id
        WHERE s.id=%s    
        """,
        (subscription_id,)
    )

def get_all_subscriptions():
    return fetch_all(
        """
        SELECT
            s.id,
            s.customer_id,
            c.full_name,
            s.plan_id,
            p.name AS plan_name,
            s.start_date,
            s.end_date,
            s.status
        FROM subscriptions s
        JOIN customers c ON c.id = s.customer_id
        JOIN plans p ON p.id = s.plan_id
        ORDER BY s.id DESC
        """
    )

def expire_subscriptions():
    execute_query(
        """
        UPDATE subscriptions
        SET status='EXPIRED'
        WHERE status='ACTIVE'
        AND end_date < CURDATE()
        """
    )
    