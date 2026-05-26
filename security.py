from datetime import datetime, timedelta, timezone

from jose import jwt
from passlib.context import CryptContext

from dependencies import db_dependency
from models.user import User
from settings import ALGORITHM, SECRET_KEY


def authenticate_user(username: str, password: str, db: db_dependency):
    user: User = db.query(User).filter(User.username == username).first()
    if not user:
        return False
    if not bcrypt_context.verify(password, user.hashed_password):
        return False
    return user


def create_access_token(username: str, user_id: int, expire_delta: timedelta):
    encode = {
        "sub": username,
        "id": user_id,
    }
    expires = datetime.now(timezone.utc) + expire_delta
    encode.update({"exp": expires})

    return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)


bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
