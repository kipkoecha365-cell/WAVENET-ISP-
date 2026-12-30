from fastapi import FastAPI, HTTPException
from mysql.connector import IntegrityError, Error

from backend.app.core.config import settings

from backend.app.schemas.customer_schema import CustomerCreate
from backend.app.schemas.plan_schema import PlanCreate

from backend.app.services.customer_service import (
    register_customer,
    get_all_customers
)

from backend.app.services.plan_service import (
    create_plan,
    get_all_plans
)

from backend.app.services.subscription_service import (
    create_subscription,
    get_all_subscriptions,
    expire_subscriptions
)


from backend.app.services.payment_service import (
    simulate_payment,
    get_all_payments
)

from backend.app.services.router_service import (
    register_router,
    get_all_routers,
    update_router_status
)

from backend.app.services.analytics_service import (
    get_dashboard_statistics
)

from backend.app.simulator.network_simulator import (
    simulate_network_cycle
)
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title=settings.APP_NAME,
    description="WAVENET ISP Management API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1.5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods = ["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {
        "application": "WAVENET",
        "message": "ISP Management API",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "application": "WAVENET",
        "status": "running"
    }


@app.get("/api/dashboard")
def dashboard():
    try:

        return get_dashboard_statistics()

    except Error as exc:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        ) from exc

@app.get("/api/customers")
def customers():
    try:

        return get_all_customers()
    except Error as exc:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        ) from exc

@app.post("/api/customers",status_code=201)
def add_customer(data: CustomerCreate):

    try:
        return register_customer(data)

    except IntegrityError as exc:
        raise HTTPException(
            status_code=409,
            detail="Customer email or record already exists"
        ) from exc

    except Error as exc:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        ) from exc

@app.get("/api/plans")
def plans():

    try:

        return get_all_plans()
    except Error as exc:

        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        ) from exc

@app.post("/api/plans", status_code=201)
def add_plan(data: PlanCreate):
    try:

        return create_plan(data)

    except IntegrityError as exc:

        raise HTTPException(
            status_code=409,
            detail="Plan name already exists"
        ) from exc

    except Error as exc:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        ) from exc

@app.get("/api/subscriptions")
def subscriptions():

    try:

        return get_all_subscriptions()

    except Error as exc:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        ) from exc

@app.post("/api/subscriptions")
def add_subscription(
    customer_id: int,
    plan_id: int,
    duration_days: int = 30 
):
    try:
        return create_subscription(
            customer_id,
            plan_id,
            duration_days
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)

        ) from exc

    except Error as exc:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        ) from exc

@app.post("/api/subscription/expire")
def expire():

    try:
        expire_subscriptions()
        return {"message": "Expiry processing completed"}
    except Error as exc:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        ) from exc

@app.get("/api/payments")
def payments():
    try:
        return get_all_payments()

    except Error as exc:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"

        ) from exc

@app.post("/api/payments/simulate")
def payment(
    customer_id: int,
    amount: float,
    method: str = "SIMULATED_MPESA"
):
    try:
        return simulate_payment(
            customer_id,
            amount,
            method
        )

    except LookupError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc)
        ) from exc

    except Error as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc)
        ) from exc

    except ValueError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc)
        ) from exc

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        ) from exc

    except Error as exc:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        ) from exc

@app.get("/api/routers")
def routers():

    try:
        return get_all_routers()

    except Error as exc:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        ) from exc


@app.post("/api/routers")
def add_router(
    router_name: str,
    site: str,
    management_ip: str | None = None
):
    try:
        return register_router(
            router_name,
            site,
            management_ip
        )

    except IntegrityError as exc:
        raise HTTPException(
            status_code=409,
            detail="Router name already exists"
        ) from exc

@app.patch("/api/routers/{router_id}/status")
def change_router_status(
    router_id: int,
    status: str
):

    try:
        result = update_router_status(
            router_id,
            status
        )

        if not result:
            raise HTTPException(
                status_code=404,
                detail="Router not found"
            )

        return result

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)


        ) from exc

@app.post("/api/simulator/network")
def network_simulation():
    try:

        return simulate_network_cycle()

    except Error as exc:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        ) from exc
    

