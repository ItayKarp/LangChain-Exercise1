from contextlib import asynccontextmanager
from fastapi import FastAPI
from langchain_mcp_adapters.client import MultiServerMCPClient

from app.infrastructure.db.init_mongo import MongoManager
from app.infrastructure.db.init_redis import RedisManager
from app.core.mcp_config import get_mcp_config

@asynccontextmanager
async def lifespan(app: FastAPI):
    await MongoManager.init()
    await RedisManager.init()
    async with MultiServerMCPClient(get_mcp_config()) as client:
        app.state.mcp_client = client

        yield

    await MongoManager.close()
    await RedisManager.close()