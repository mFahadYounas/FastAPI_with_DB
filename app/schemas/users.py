from pydantic import BaseModel, EmailStr


class UserResponse(BaseModel):
    user_id: int
    name: str
    email: EmailStr
    password: str

    class Config:
        from_attributes = True
