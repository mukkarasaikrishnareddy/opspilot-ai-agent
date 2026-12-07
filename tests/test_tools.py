import pytest
from app.tools import check_service_health

def test_healthy_service():
    result = check_service_health("opspilot-api")

    assert result["status"] == "healthy"

def test_unhealthy_service():
    result = check_service_health("demo-worker")

    assert result["status"] == "unhealthy"

def test_unknown_service():
    with pytest.raises(ValueError):
        check_service_health("unknown-service")