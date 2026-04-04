from fastapi import APIRouter,Response, Depends, Cookie, HTTPException, status

from app.models.dtos import LoginDTO, RegisterDTO
from app.models.schemas import RegisterSchema, LoginSchema
from app.api.dependencies import get_auth_service
from app.services.authentication_services import AuthenticationServices

auth_router = APIRouter(prefix="/auth")

@auth_router.post("/register")
def register(
        body: RegisterSchema,
        auth_service: AuthenticationServices = Depends(get_auth_service)
):
    dto = RegisterDTO(**body.model_dump())
    return auth_service.register(dto)

@auth_router.post("/login")
def login(
        body: LoginSchema,
        auth_service: AuthenticationServices = Depends(get_auth_service)
):
    dto = LoginDTO(**body.model_dump())
    return auth_service.login(dto)

@auth_router.post("/refresh")
def refresh(
        response: Response,
        refresh_token: str = Cookie(None),
        auth_service: AuthenticationServices = Depends(get_auth_service)
):
    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token missing"
        )

    tokens = auth_service.refresh_access_token(refresh_token)

    response.set_cookie(
        key="refresh_token",
        value=tokens["refresh_token"],
        httponly=True,
        secure=True,
        samesite="strict",
        max_age= 7 * 24 * 60 * 60
    )

    return {"access_token": tokens["access_token"], "token_type": "bearer"}