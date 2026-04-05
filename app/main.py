from fastapi import FastAPI
from app._core.lifespan import lifespan
from app.api.routers import auth_router, ai_router

app = FastAPI(lifespan=lifespan)

app.include_router(auth_router)
app.include_router(ai_router)