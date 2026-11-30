import hashlib
from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.users.models import User
from .models import AuthSession

security = HTTPBearer(auto_error=False)

def get_current_user(
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    # Берем токен либо из заголовка Bearer, либо из Cookie
    token = credentials.credentials if credentials else request.cookies.get("session_token")
    
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
        
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    
    # Ищем сессию
    session = db.query(AuthSession).filter(
        AuthSession.token_hash == token_hash,
        AuthSession.expires_at > datetime.utcnow()
    ).first()
    
    if not session:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
        
    return db.query(User).filter(User.id == session.user_id).first()