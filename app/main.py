
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.tools import check_service_health

app = FastAPI(title="OpsPilot AI Agent")

class HealthRequest(BaseModel):
    service_name: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/tools/health-check")
def health_check(request: HealthRequest):

    try:
        result = check_service_health(
            request.service_name
        )
        return result

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
