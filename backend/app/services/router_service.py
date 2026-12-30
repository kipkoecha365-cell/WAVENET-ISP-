

from backend.app.database.operations import (
    fetch_all,
    fetch_one,
    execute_query
)

def register_router(router_name, site, management_ip=None):
    router_id = execute_query(
        """
        INSERT INTO routers (
            router_name,
            site,
            management_ip,
            status
        )
        VALUES (%s, %s, %s, 'OFFLINE')
        """,
        (router_name, site, management_ip)
    )

    return get_router(router_id)

def get_router(router_id):
    return fetch_one(
        "SELECT * FROM routers WHERE id=%s",
        (router_id,)
    )

def get_all_routers():
    return fetch_all(
        "SELECT * FROM routers ORDER BY id DESC"
    )

def update_router_status(router_id, status):
    allowed = {
        "ONLINE",
        "OFFLINE",
        "MAINTENANCE"
    }

    if status not in allowed:
        raise ValueError("Invalid router status")

    execute_query(
        """
        UPDATE routers
        SET status=%s, last_seen=NOW()
        WHERE id=%s
        """,
        (status, router_id)
    )

    return get_router(router_id)