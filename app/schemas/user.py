from pydantic import BaseModel, ConfigDict, EmailStr ,field_validator
from app.core.security import hash_password
from typing import Optional
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    profile_picture: Optional[str] = None

    @field_validator("profile_picture", mode="before")
    def add_base_url(cls, v):
        if v:
            return f"http://localhost:8000/{v}"
        return v
    model_config = ConfigDict(from_attributes=True)