from fastapi import Depends
from app.core.config import mongo_client
from app.infrastructure.repositories.authentication_repository import AuthenticationRepository
from app.services.authentication_services import AuthenticationServices

def get_auth_repo() -> AuthenticationRepository:
    return AuthenticationRepository(mongo_client)

def get_auth_service(
    repo: AuthenticationRepository = Depends(get_auth_repo)
) -> AuthenticationServices:
    return AuthenticationServices(repo, mongo_client)