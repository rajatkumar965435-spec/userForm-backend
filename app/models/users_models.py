from pydantic import BaseModel, EmailStr
from typing import List

class User(BaseModel):
    firstname: str
    lastname: str
    email: EmailStr
    phonenumber: str
    gender: str
    subjects: List[str]
    about: str