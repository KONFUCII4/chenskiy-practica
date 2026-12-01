from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import Optional, List
from app.database import get_db
from app.auth.dependencies import get_current_user
from app.users.models import User
from . import schemas, service

router = APIRouter()

#Создание 
@router.post("/", response_model=schemas.TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    task_in: schemas.TaskCreate, 
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user) # Только для авторизованных
):
    return service.create_task(db, task_in, current_user.id)

#Cписок с фильтрами
@router.get("/", response_model=schemas.TaskListResponse)
def get_tasks(
    status: Optional[str] = None,
    priority: Optional[str] = None,
    search: Optional[str] = None,
    limit: int = 10,
    offset: int = 0,
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    return service.get_tasks(db, current_user.id, status, priority, search, limit, offset)

#Получение одной
@router.get("/{task_id}", response_model=schemas.TaskResponse)
def get_task(
    task_id: int, 
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    return service.get_task(db, task_id, current_user.id)

#Обновление (PATCH)
@router.patch("/{task_id}", response_model=schemas.TaskResponse)
def update_task(
    task_id: int,
    task_in: schemas.TaskUpdate,
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    return service.update_task(db, task_id, task_in, current_user.id)

#Удаление (DELETE)
@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int, 
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    service.delete_task(db, task_id, current_user.id)
    return None