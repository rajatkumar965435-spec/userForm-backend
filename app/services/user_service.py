from typing import Any

from fastapi import HTTPException, status
from pydantic import EmailStr
from pymongo.errors import DuplicateKeyError, PyMongoError

from app.config.database import get_users_collection
from app.models.users_models import User

def find_user_by_email(email: EmailStr) -> dict[str, Any] | None:
    try:
        return get_users_collection().find_one({"email": str(email)})
    except PyMongoError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database temporarily unavailable",
        ) from exc


def create_user(user: User) -> None:
    try:
        get_users_collection().insert_one(user.model_dump(exclude_none=True))
    except DuplicateKeyError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User already exists",
        ) from exc
    except PyMongoError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database temporarily unavailable",
        ) from exc
