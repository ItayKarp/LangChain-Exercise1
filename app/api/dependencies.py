from fastapi import Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.config import mongo_client
from app.infrastructure.repositories.authentication_repository import AuthenticationRepository
from app.services.authentication_services import AuthenticationServices
from app.core.config import redis_client

security = HTTPBearer()

def get_auth_repo() -> AuthenticationRepository:
    return AuthenticationRepository(mongo_client)

def get_auth_service(
    repo: AuthenticationRepository = Depends(get_auth_repo)
) -> AuthenticationServices:
    return AuthenticationServices(repo)


def get_token_and_verify(credentials: HTTPAuthorizationCredentials = Depends(security)):
    if credentials.scheme.lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication scheme"
        )

    token = credentials.credentials
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token missing or invalid"
        )
    return token

def get_user_id(token):
    user_id = token.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication scheme"
        )
    return user_id


def rate_limit_login(request:Request):
    client_ip = request.client.host
    redis_key = f"rate_limit:login:{client_ip}"

    attempts = redis_client.incr(redis_key)

    if attempts == 1:
        redis_client.expire(redis_key, 60)

    if attempts > 5:
        ttl = redis_client.ttl(redis_key)
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=f"Too many login attempts. Please try again in {ttl} seconds.",
            headers={"Retry-After": str(ttl)}
        )