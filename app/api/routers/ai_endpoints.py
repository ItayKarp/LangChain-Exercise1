from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.models.schemas import AIQuerySchema
from app.api.dependencies import get_token_and_verify, get_user_id

security = HTTPBearer()

ai_router = APIRouter()

@ai_router.post("/chat")
def ai_query(body: AIQuerySchema , credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = get_token_and_verify(credentials)
    user_id = get_user_id(token)
