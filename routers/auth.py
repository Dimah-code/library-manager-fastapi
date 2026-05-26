from datetime import timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from starlette import status

from dependencies import db_dependency
from models.user import Token, User, UserRequest
from security import authenticate_user, bcrypt_context, create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


@router.post("/register")
async def create_user(db: db_dependency, request: UserRequest):
    user_model = User(
        email=request.email,
        username=request.username,
        first_name=request.first_name,
        last_name=request.last_name,
        role=request.role,
        hashed_password=bcrypt_context.hash(request.password),
        is_active=True,
    )

    db.add(user_model)
    db.commit()


@router.post("/token")
async def login_to_get_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: db_dependency,
):
    user = authenticate_user(form_data.username, form_data.password, db)

    if not user:
        return HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication failed!",
        )
    token = create_access_token(user.username, user.id, timedelta(minutes=20))

    return Token(access_token=token, token_type="Bearer")
