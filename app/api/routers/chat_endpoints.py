from fastapi import APIRouter, Depends, Request
from app.api.auth_dependencies import get_current_user
from app.api.dependencies import get_chat_repo

chat_router = APIRouter(tags=["chats"])

@chat_router.get("/chats")
async def load_chats(
        user_id: str = Depends(get_current_user),
        chat_repo = Depends(get_chat_repo)
):
    return await chat_repo.get_chats(user_id)

@chat_router.get("/chat/{chat_id}")
async def load_chat(
        chat_id: str,
        user_id: str = Depends(get_current_user),
        chat_repo = Depends(get_chat_repo)
):
    return await chat_repo.get_chat(chat_id, user_id)