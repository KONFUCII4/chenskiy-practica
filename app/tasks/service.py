from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import Optional
from . import models, schemas

# Создание задачи
def create_task(db: Session, task_in: schemas.TaskCreate, user_id: int):
    new_task = models.Task(
        **task_in.model_dump(), # Распаковываем данные
        owner_id=user_id        # Владелец назначается сервером!
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

# Список задач с фильтрацией и пагинацией
def get_tasks(
    db: Session, 
    user_id: int, 
    status: Optional[str] = None, 
    priority: Optional[str] = None, 
    search: Optional[str] = None, 
    limit: int = 10, 
    offset: int = 0
):
    # Базовый запрос: только задачи текущего пользователя
    query = db.query(models.Task).filter(models.Task.owner_id == user_id)

    # Применяем фильтры, если они переданы
    if status:
        query = query.filter(models.Task.status == status)
    if priority:
        query = query.filter(models.Task.priority == priority)
    if search:
        # Поиск по заголовку или описанию (без учета регистра)
        search_filter = f"%{search}%"
        query = query.filter(
            models.Task.title.ilike(search_filter) | models.Task.description.ilike(search_filter)
        )

    # Считаем общее количество до применения limit и offset
    total = query.count()

    # Сортировка (стабильная) и пагинация
    tasks = query.order_by(models.Task.created_at.desc()).offset(offset).limit(limit).all()

    return {"items": tasks, "total": total}

#Получение одной задачи
def get_task(db: Session, task_id: int, user_id: int):
    task = db.query(models.Task).filter(
        models.Task.id == task_id, 
        models.Task.owner_id == user_id # Проверка владельца
    ).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

#День 7
def update_task(db: Session, task_id: int, task_in: schemas.TaskUpdate, user_id: int):
    task = get_task(db, task_id, user_id) # Сначала проверяем, что задача наша

    # exclude_unset=True берет только те поля, которые передал пользователь
    update_data = task_in.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        setattr(task, key, value) # Обновляем поля

    db.commit()
    db.refresh(task)
    return task

#Удаление задачи
def delete_task(db: Session, task_id: int, user_id: int):
    task = get_task(db, task_id, user_id) # Проверяем владельца
    
    db.delete(task)
    db.commit()
    return None