
import pytest

from backend.app.services.payment_service import simulate_payment

def test_rejects_zero_payment():
    with pytest.raises(ValueError):
        simulate_payment(1,0)

def test_rejects_negative_payment():
    with pytest.raises(ValueError):
        simulate_payment(1, -100)

def test_rejects_invalid_payment_method():
    with pytest.raises(ValueError):
        simulate_payment(1, 500, "BITCOIN")