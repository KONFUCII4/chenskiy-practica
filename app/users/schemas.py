from pydantic import BaseModel, Field
from typing import Optional

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3)
    password: str = Field(..., min_length=6)

class UserResponse(BaseModel):
    id: int
    username: str
    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    username: Optional[str] = None