from fastapi import APIRouter, Depends, HTTPException
from pydantic import EmailStr
from app.dependencies import require_api_key
from app.models.users_models import User
from app.services.user_service import create_user, find_user_by_email

router = APIRouter(tags=["user"])


@router.post("/adduser")
def add_user(user: User) -> dict[str, str]:
    if find_user_by_email(user.email):
        raise HTTPException(status_code=409, detail="User already exists")

    create_user(user)
    return {"msg": "User successfully added"}


@router.get("/getuser", dependencies=[Depends(require_api_key)])
def get_user(email: EmailStr) -> dict[str, object]:
    user = find_user_by_email(email)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    user["_id"] = str(user["_id"])
    return {
        "status": "successfully fetched",
        "data": user,
    }
