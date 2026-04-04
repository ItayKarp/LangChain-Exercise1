from pydantic_settings import BaseSettings, SettingsConfigDict
import redis
from pymongo import MongoClient
from pymongo.server_api import ServerApi

class Settings(BaseSettings):
    openai_api_key: str
    mongodb_uri: str
    redis_host: str
    redis_port: int
    redis_user: str
    redis_pass: str
    debug_mode: bool = False
    secret_jwt_key: str
    jwt_algorithm: str
    jwt_private_key_path: str
    jwt_public_key_path: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    @property
    def private_key(self) -> str:
        with open(self.jwt_private_key_path, "r") as f:
            return f.read()

    @property
    def public_key(self) -> str:
        with open(self.jwt_public_key_path, "r") as f:
            return f.read()

settings = Settings()

redis_client = redis.Redis(
    host=settings.redis_host,
    port=settings.redis_port,
    username=settings.redis_user,
    password=settings.redis_pass,
    decode_responses=True
)

mongo_client = MongoClient(
    settings.mongodb_uri,
    server_api=ServerApi('1')
)