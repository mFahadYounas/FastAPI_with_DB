from pydantic import BaseModel, EmailStr


class UserResponse(BaseModel):
    name: str
    email: EmailStr
    password: str

    class Config:
        from_attributes = True
