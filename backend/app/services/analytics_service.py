from backend.app.database.operations import fetch_one


def get_dashboard_statistics():

    result = fetch_one(
        """
        SELECT

        (SELECT COUNT(*)
        FROM customers)
        AS total_customers,

        (SELECT COUNT(*)
        FROM customers
        WHERE status = 'ACTIVE')
        AS active_customers,

        (SELECT COUNT(*)
        FROM subscriptions
        WHERE status = 'ACTIVE'
        AND end_date >= CURDATE())
        AS active_subscriptions,

        (SELECT COUNT(*)
        FROM routers
        WHERE status = 'ONLINE')
        AS online_routers,

        (SELECT COUNT(*)
        FROM routers)
        AS total_routers,

        (SELECT COALESCE(SUM(amount), 0)
        FROM payments
        WHERE status = 'SUCCESS'
        AND MONTH(paid_at) = MONTH(CURDATE())
        AND YEAR(paid_at) = YEAR(CURDATE()))
        AS monthly_revenue
        """
    )

    return result