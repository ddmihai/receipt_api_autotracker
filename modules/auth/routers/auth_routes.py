from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from config.connection import get_db
from modules.auth.schemas.auth_schemas import LoginRequest, MessageResponse
from modules.auth.services.auth_services import AuthService

auth_router = APIRouter()


@auth_router.post("/login", response_model=MessageResponse)
def login(payload: LoginRequest, response: Response, db: Session = Depends(get_db)):
    token = AuthService.login(
        email=payload.email,
        password=payload.password,
        db=db
    )

    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,       # not accessible via JS
        secure=True,         # HTTPS only — set False for local dev
        samesite="lax",      # CSRF protection
        max_age=1800         # 30 minutes in seconds
    )

    return {"message": "Logged in successfully"}