# API Yatube
REST API для сервиса Yatube.

## Стек API
1) Python 3.16 
2) Django 5.2.20
3) Django REST Framework
4) JWT-аутентификация (djangorestframework-simplejwt) 5.5.1

## Функционал API
1) Посты (`/api/v1/posts/`): создание, чтение, изменение и удаление постов. Изменять и удалять пост может только автор.
2) Комментарии (`/api/v1/posts/{post_id}/comments/`): CRUD для комментариев к постам. Изменять и удалять комментари может только автор.
3) Группы** (`/api/v1/groups/`): только чтение.
4) Подписки (`/api/v1/follow/`): чтение своих подписок и создание новых.
4) Пагинация: по умолчанию 10 объектов на страницу.
5) Аутентификация: JWT. Для доступа к изменению и созданию объектов нужен токен.

## Как развернуть проект
1. Клонируйте репозиторий
    ```bash
    git clone git@github.com:AADrachuk/api_final_yatube.git
    cd api_final_yatube
2. Создайте и активируйте виртуальное окружение
    ```bash
    python3 -m venv venv
    source venv/bin/activate
3. Установите зависимости
    ```bash
    pip install -r requirements.txt
4. Выполните миграции
    ```bash
    cd yatube_api
    python manage.py migrate
5. Запустите сервер
    ```bash
    python manage.py runserver

## Примеры запросов и ответов
1. Получить список постов (без авторизации) 
    - Запрос: 
        curl http://127.0.0.1:8000/api/v1/posts/
    - Пример ответа:
        {
            "count": 25,
            "next": "http://127.0.0.1:8000/api/v1/posts/?limit=10&offset=10",
            "previous": null,
            "results": [
                {
                    "id": 1,
                    "author": "testuser",
                    "text": "Первый пост",
                    "pub_date": "2026-12-08T12:00:00Z",
                    "image": null,
                    "group": null
                }
            ]
        }
2. Создать пост (авторизованный пользователь)
    - Запрос:
        curl -X POST http://127.0.0.1:8000/api/v1/posts/ \
        -H "Authorization: Bearer <access_token>" \
        -H "Content-Type: application/json" \
        -d '{"text": "Новый пост"}'
    - Пример ответа:
        {
            "id": 26,
            "author": "testuser",
            "text": "Новый пост",
            "pub_date": "2026-12-08T12:30:00Z",
            "image": null,
            "group": null
        }
3. Добавить комментарий к посту
    - Запрос:
        curl -X POST http://127.0.0.1:8000/api/v1/posts/1/comments/ \
        -H "Authorization: Bearer <access_token>" \
        -H "Content-Type: application/json" \
        -d '{"text": "Отличный пост!"}'
    - Пример ответа:
        {
            "id": 1,
            "author": "testuser",
            "post": 1,
            "text": "Отличный пост!",
            "created": "2026-12-08T12:31:00Z"
        }

## Автор 
[AADrachuk](https://github.com/AADrachuk)