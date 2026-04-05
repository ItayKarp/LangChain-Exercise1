from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer
from starlette.responses import StreamingResponse

from app._models.schemas import AIQuerySchema
from app.api.dependencies import get_current_user

security = HTTPBearer()

ai_router = APIRouter()

@ai_router.post("/chat")
async def ai_query(
        body: AIQuerySchema,
        user_id: str = Depends(get_current_user(security)),
):
    stream = await AgentOrchestrator.run(user_id, body)
    return StreamingResponse(stream, media_type="text/plain")