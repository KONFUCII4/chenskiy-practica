from fastapi import APIRouter
from . import service

router = APIRouter()

@router.get("") # Пустая строка, так как префикс мы зададим в main.py
def health_check():
    return service.get_health_status()