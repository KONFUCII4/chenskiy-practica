from fastapi import FastAPI
from app.database import engine, Base

# 1. Импортируем модели (чтобы SQLAlchemy создал таблицы)
from app.users import models as user_models
from app.auth import models as auth_models
from app.tasks import models as task_models

# 2. Импортируем роутеры
from app.users.router import router as users_router
from app.auth.router import router as auth_router
from app.health.router import router as health_router
from app.tasks.router import router as tasks_router

# 3. Создаем таблицы в базе данных
Base.metadata.create_all(bind=engine)

# 4. Создаем приложение
app = FastAPI(title="Task Manager API")

# 5. Подключаем роутеры
app.include_router(users_router, prefix="/api/users", tags=["Users"])
app.include_router(auth_router, prefix="/api/auth", tags=["Auth"])
app.include_router(health_router, prefix="/api/health", tags=["Health"])
app.include_router(tasks_router, prefix="/api/tasks", tags=["Tasks"])

@app.get("/")
def root():
    return {"message": "API is running. Go to /docs"}