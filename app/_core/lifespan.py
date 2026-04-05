from contextlib import asynccontextmanager
from fastapi import FastAPI
from app._infrastructure.db.init_mongo import MongoManager
from app._infrastructure.db.init_redis import RedisManager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await MongoManager.init()
    await RedisManager.init()

    yield

    await MongoManager.close()
    await RedisManager.close()