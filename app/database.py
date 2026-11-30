from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Путь к базе данных SQLite
SQLALCHEMY_DATABASE_URL = "sqlite:///./taskbox.db"

# Создаем движок (check_same_thread=False нужен для SQLite в FastAPI)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Фабрика сессий
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Базовый класс для моделей
Base = declarative_base()

# Зависимость для получения сессии БД в эндпоинтах
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()