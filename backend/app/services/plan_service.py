

from backend.app.database.operations import (
    fetch_all,
    fetch_one,
    execute_query
)

def create_plan(data):
    plan_id = execute_query(
        """
        INSERT INTO plans (
            name,
            download_mbps,
            upload_mbps,
            monthly_price,
            data_cap_gb
        )
        VALUES (%s, %s, %s, %s, %s)

        """,
        (
            data.name,
            data.download_mbps,
            data.upload_mbps,
            data.monthly_price,
            data.data_cap_gb

        )
    )

    return get_plan(plan_id)

def get_all_plans():
    return fetch_all(
        """
        SELECT *
        FROM plans
        ORDER BY monthly_price ASC
        """
    )

def get_plan(plan_id):
    return fetch_one(
        """
        SELECT *
        FROM plans
        WHERE id = %s
        """,
        (plan_id,)
    )

def deactivate_plan(plan_id):
    execute_query(
        """
        UPDATE plans
        SET is_active = False
        WHERE id = %s
        """,
        (plan_id,)

    )

    return get_plan(plan_id)
         