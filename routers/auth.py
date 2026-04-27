from fastapi import APIRouter

from models.user import User, UserRequest


router = APIRouter()

@router.post("/auth")
async def create_user(create_user_request: UserRequest):
    create_user_request = User(
        email=create_user_request.email,
        username=create_user_request.username,
        first_name=create_user_request.first_name,
        last_name=create_user_request.last_name,
        hashed_password=create_user_request.password,
        is_active=True
    )

    return None