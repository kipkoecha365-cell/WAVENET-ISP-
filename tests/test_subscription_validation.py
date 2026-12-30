
import pytest
from backend.app.services.subscription_service import create_subscription


def test_subscription_rejects_zero_duration():
    with pytest.raises(ValueError):
        create_subscription(1, 1, 0)

def test_subscription_rejects_negative_duration():
    with pytest.raises(ValueError):
        create_subscription(1, 1, -5)
        