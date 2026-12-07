def check_service_health(service_name: str) -> dict:
    """
    check the health status of a regesterd service."""
    services = {
        "opspilot-api": {
            "status": "healthy",
            "cpu_usage": "25",
            "memory_usage": "40"
        },
        "demo-worker":{
            "status": "unhealthy",
            "cpu_usage": "95",
            "memory_usage": "90"
        }
    }
    if service_name not in services:
        raise ValueError("Service not found")
    return {
        "service": service_name,
        **services[service_name]
    }