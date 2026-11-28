# API для социальной сети Yatube

REST API сервис для платформы блогов **Yatube**.
Позволяет просматривать и публиковать посты, оставлять комментарии, просматривать сообщества, подписываться на авторов и управлять доступом с помощью JWT-токенов.

## Стек технологий

* **Python 3.14.3**
* **Django 5.2.12**
* **Django REST Framework (DRF)**
* **Simple JWT / Djoser** - аутентификация по JWT-токенам.

---

## Как запустить проект локально

1. **Клонируйте репозиторий и перейдите в директорию проекта:**
   ```bash
   git clone git@github.com:ElviraKamalova/api-final-yatube-new.git
   cd api-final-yatube-new
   ```

2. **Создайте и активируйте виртуальное окружение:**
   * Для Linux / macOS:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
   * Для Windows:
     ```bash
     python -m venv venv
     venv/Scripts/activate
     ```

3. **Установите зависимости из файла `requirements.txt`:**
   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Перейдите в директорию с `manage.py` и выполните миграции:**
   ```bash
   cd yatube_api
   python manage.py migrate
   ```

5. **Запустите сервер разработки:**
   ```bash
   python manage.py runserver
   ```
   После запуска проект будет доступен по адресу `http://127.0.0.1:8000/`
   Интерактивная документация ReDoc доступна по адресу: `http://127.0.0.1:8000/redoc/`

---

## Примеры запросов к API

### 1. Получение JWT-токена
**Запрос:**
`POST /api/v1/jwt/create/`
```json
{
  "username": "user_example",
  "password": "your_password"
}
```

### 2. Создание новой публикации
**Запрос:**
`POST /api/v1/posts/`  
**Заголовок:** `Authorization: Bearer <ваш_access_токен>`
```json
{
 "text": "Текст моей первой публикации через API",
 "group": 1
}
```
**Ответ (`201 Created`):**
```json
{
  "id": 15,
  "author": "user_example",
  "text": "Текст моей первой публикации через API",
  "pub_date": "2026-11-28T11:00:00Z",
  "image": null,
  "group": 1
}
```

### 3. Получение списка публикаций с пагинацией
**Запрос:**
`GET /api/v1/posts/?limit=2&offset=0`

### 4. Подписка на автора
**Запрос:**
`POST /api/v1/follow/`  
**Заголовок:** `Authorization: Bearer <ваш_access_токен>`
```json
{
 "following": "ivan_ivanov"
}
```

## Автор

* [ElviraKamalova](https://github.com/ElviraKamalova)
