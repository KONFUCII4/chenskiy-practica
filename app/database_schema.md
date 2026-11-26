# Схема базы данных (Черновик)

## Таблица: users (Пользователи)
- id (Integer, Primary Key) - Уникальный ID
- email (String, Unique) - Почта
- hashed_password (String) - Пароль
- is_active (Boolean) - Активен ли аккаунт
- created_at (DateTime) - Дата регистрации

## Таблица: tasks (Задачи)
- id (Integer, Primary Key) - Уникальный ID
- title (String) - Название задачи
- description (Text) - Описание (может быть пустым)
- status (String) - Статус (например, "todo", "in_progress", "done")
- owner_id (Integer, Foreign Key -> users.id) - Кто создал задачу
- created_at (DateTime) - Дата создания

## Таблица: auth_sessions (Сессии авторизации)
- id (Integer, Primary Key) - Уникальный ID
- user_id (Integer, Foreign Key -> users.id) - Кто авторизовался
- token (String, Unique) - Токен доступа
- expires_at (DateTime) - Время окончания действия токена

## Связи:
- Один пользователь (users) может иметь много задач (tasks).
- Один пользователь (users) может иметь много сессий (auth_sessions).