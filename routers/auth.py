from fastapi import APIRouter

from models.user import User, UserRequest
from routers.book import sqlite_db_dependency
from security import authenticate_user, bcrypt_context
router = APIRouter()

@router.post("/auth")
async def create_user(db: sqlite_db_dependency, request: UserRequest):
    user_model = User(
        email=request.email,
        username=request.username,
        first_name=request.first_name,
        last_name=request.last_name,
        hashed_password=bcrypt_context.hash(request.password),
        is_active=True
    )

    db.add(user_model)
    db.commit()
