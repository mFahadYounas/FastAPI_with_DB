from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import User
from app.schemas.users import UserResponse


users_router = APIRouter()


@users_router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    results = db.query(User).all()
    return results


@users_router.post("/", response_model=UserResponse)
def post_users(new_user: UserResponse, db: Session = Depends(get_db)):
    user = User(
        user_id=new_user.user_id,
        name=new_user.name,
        email=new_user.email,
        password=new_user.password,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
