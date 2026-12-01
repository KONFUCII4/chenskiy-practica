from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

# Базовая схема (общие поля)
class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: str = "todo"
    priority: str = "medium"

# Для создания
class TaskCreate(TaskBase):
    pass # user_id мы не принимаем, он берется из токена

# Для обновления
class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None

# Для ответа
class TaskResponse(TaskBase):
    id: int
    owner_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Для списка с пагинацией
class TaskListResponse(BaseModel):
    items: List[TaskResponse]
    total: int