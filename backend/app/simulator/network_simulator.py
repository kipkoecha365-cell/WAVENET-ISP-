
from random import choice, randint

from backend.app.database.operations import (
    fetch_all,
    execute_query
)

def simulate_network_cycle():

    routers = fetch_all(
        "SELECT id, router_name, status FROM routers"
    )

    results = []

    for router in routers:

        new_status = choice([
            "ONLINE",
            "ONLINE",
            "ONLINE",
            "OFFLINE"
        ])

        execute_query(
            """
            UPDATE routers
            SET status=%s, last_seen=NOW()
            WHERE id=%s
            """,
            (new_status, router["id"])

        )

        if router["status"] == "OFFLINE" and new_status == "ONLINE":
            event = "RECOVERY"

        elif new_status == "OFFLINE":
            event = "OUTAGE"

        else:
            event = "STATUS_CHANGE"

        execute_query(
            """
            INSERT INTO network_events (
            router_id,
            event_type,
            details
            )
            VALUES (%s, %s, %s)
            """,
            (
                router["id"],
                event,
                f"SIMULATED router state: {new_status}"
            )
        )

        results.append({
            "router": router["router_name"],
            "status": new_status,
            "simulated_connected_clients": (
                randint(1, 80)
                if new_status == "ONLINE"
                else 0
            )
        })
    return results
