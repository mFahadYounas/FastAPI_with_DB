from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import User
from app.schemas.users import UserResponse
from typing import cast


users_router = APIRouter()


@users_router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    results = db.query(User).all()
    return results


@users_router.post("/", response_model=UserResponse)
def post_user(new_user: UserResponse, db: Session = Depends(get_db)):
    user = User(
        name=new_user.name,
        email=new_user.email,
        password=new_user.password,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@users_router.delete("/{id}", response_model=UserResponse)
def delete_user(id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User does not exist!")
    db.delete(user)
    db.commit()
    return user


@users_router.put("/{id}", response_model=UserResponse)
def update_user(id: int, user_update: UserResponse, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found!")

    user_update = cast(User, user_update)
    user.email = user_update.email
    user.name = user_update.name
    user.password = user_update.password
    db.commit()
    db.refresh(user)
    return user
