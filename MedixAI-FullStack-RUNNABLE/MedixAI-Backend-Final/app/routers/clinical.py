
from fastapi import APIRouter
from app.services.ai_service import ai_service
from app.utils.history import save_history

router = APIRouter()

@router.post("/analyze")
async def analyze(data: dict):
    result = await ai_service.generate_clinical_summary(data)
    save_history(data, result)
    return result
