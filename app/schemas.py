from typing import Literal
from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    role: Literal["patient", "doctor"] = "patient"


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: str
    status: str

    model_config = {"from_attributes": True}