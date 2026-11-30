from fastapi import APIRouter, Depends, Response, Request
from sqlalchemy.orm import Session
from app.database import get_db
from app.users.models import User
from . import schemas, service, dependencies
from .models import AuthSession
import hashlib

router = APIRouter()

@router.post("/login")
def login(response: Response, user_data: schemas.UserLogin, db: Session = Depends(get_db)):
    # Получаем токен через сервис
    token = service.authenticate_and_create_session(db, user_data.username, user_data.password)
    
    # Устанавливаем Cookie
    response.set_cookie(
        key="session_token", 
        value=token, 
        httponly=True, 
        max_age=86400
    )
    return {"access_token": token, "token_type": "bearer"}


@router.post("/logout", status_code=204)
def logout(
    request: Request, 
    response: Response, 
    current_user: User = Depends(dependencies.get_current_user), 
    db: Session = Depends(get_db)
):
    # Достаем токен из куки или заголовка
    token = request.cookies.get("session_token") or request.headers.get("Authorization", "").replace("Bearer ", "")
    
    if token:
        token_hash = hashlib.sha256(token.encode()).hexdigest()
        db.query(AuthSession).filter(AuthSession.token_hash == token_hash).delete()
        db.commit()
    
    response.delete_cookie("session_token")
    return