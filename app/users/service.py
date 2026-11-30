from sqlalchemy.orm import Session
from passlib.context import CryptContext
from fastapi import HTTPException
from . import models, schemas

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def create_user(db: Session, user: schemas.UserCreate):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=409, detail="Username already registered")
    
    hashed_password = pwd_context.hash(user.password)
    new_user = models.User(username=user.username, password_hash=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def update_user(db: Session, current_user: models.User, user_update: schemas.UserUpdate):
    if user_update.username and user_update.username != current_user.username:
        # Проверка, не занято ли новое имя
        existing_user = db.query(models.User).filter(models.User.username == user_update.username).first()
        if existing_user:
            raise HTTPException(status_code=409, detail="Username already taken")
        
        current_user.username = user_update.username
        
    db.commit()
    db.refresh(current_user)
    return current_user