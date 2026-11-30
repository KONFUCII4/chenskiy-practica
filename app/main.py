from fastapi import FastAPI
from app.database import engine, Base

# 1. Сначала импортируем ВСЕ модели
from app.users import models as user_models
from app.auth import models as auth_models
from app.tasks import models as task_models  # 👈 ОБЯЗАТЕЛЬНО ДОБАВЬ ЭТУ СТРОКУ

# 2. Импортируем роутеры
from app.users.router import router as users_router
from app.auth.router import router as auth_router
from app.health.router import router as health_router

# 3. Создаем таблицы (теперь SQLAlchemy видит и User, и Task)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Manager API")

# 4. Подключаем роутеры
app.include_router(users_router, prefix="/api/users", tags=["Users"])
app.include_router(auth_router, prefix="/api/auth", tags=["Auth"])
app.include_router(health_router, prefix="/api/health", tags=["Health"])