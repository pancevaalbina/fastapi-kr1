# app.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from pydantic import ValidationError # Импортируем для обработки ошибок валидации (не обязательно, но полезно)
import models
import feedback_storage

# --- Задание 1.1: Создание экземпляра приложения ---
# Имя переменной может быть любым, например 'application' или 'my_super_app'
# По умолчанию uvicorn ищет переменную с именем 'app', но мы можем указать другую.
app = FastAPI(title="Контрольная работа №1", description="Примеры всех заданий")

# --- Задание 1.4: Создаем экземпляр пользователя из models.User ---
# Просто создаем объект пользователя. Можешь вписать свои имя и фамилию.
my_user = models.User(name="Альбина Панчева", id=1)

# --- Задание 1.1: Корневой маршрут "/" ---
@app.get("/")
async def read_root():
    """
    Возвращает приветственное сообщение.
    Чтобы проверить автоперезагрузку, поменяй текст на:
    {"message": "Автоперезагрузка действительно работает"}
    """
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

# --- Задание 1.2: Маршрут для возврата HTML страницы ---
@app.get("/html")
# Не "/", как в задании, а "/html", чтобы не перекрывать основной маршрут из 1.1
# Так мы сохраним оба задания рабочими.
async def get_html_page():
    """
    Возвращает HTML-страницу index.html.
    FastAPI сам поймет, что это файл, благодаря FileResponse.
    """
    return FileResponse("index.html")

# --- Задание 1.3: POST-маршрут для калькулятора ---
@app.post("/calculate")
async def calculate_sum(num1: float, num2: float):
    """
    Принимает два числа в POST-запросе и возвращает их сумму.
    Данные передаются как параметры запроса (query parameters).
    Пример запроса: POST /calculate?num1=5&num2=10
    """
    result = num1 + num2
    return {"result": result}

# --- Задание 1.4: GET-маршрут для получения пользователя ---
@app.get("/users")
async def get_user():
    """
    Возвращает данные пользователя, созданного ранее.
    """
    # Просто возвращаем наш объект my_user. FastAPI сам преобразует его в JSON.
    return my_user

# --- Задание 1.5: POST-маршрут для проверки возраста ---
@app.post("/user")
async def check_if_adult(user_data: models.UserWithAge):
    """
    Принимает JSON с именем и возрастом, возвращает те же данные + флаг is_adult.
    FastAPI автоматически преобразует JSON в объект models.UserWithAge.
    """
    is_adult = user_data.age >= 18
    # Возвращаем словарь, добавляя новое поле
    return {
        "name": user_data.name,
        "age": user_data.age,
        "is_adult": is_adult
    }

# --- Задание 2.1: POST-маршрут для приема отзывов (без валидации) ---
@app.post("/feedback_simple")
async def create_feedback_simple(feedback: models.Feedback):
    """
    Принимает простой отзыв, сохраняет его в список и благодарит пользователя.
    """
    # Сохраняем отзыв в нашу "базу данных" как словарь
    feedback_storage.feedbacks_db.append(feedback.model_dump()) # .model_dump() превращает модель в словарь
    # Возвращаем сообщение об успехе
    return {"message": f"Feedback received. Thank you, {feedback.name}."}

# --- Задание 2.2: POST-маршрут для отзывов С ВАЛИДАЦИЕЙ ---
@app.post("/feedback")
async def create_feedback_with_validation(feedback: models.FeedbackWithValidation):
    """
    Принимает отзыв, проверяет его на длину и запрещенные слова,
    сохраняет и благодарит пользователя.
    """
    
    feedback_storage.feedbacks_db.append(feedback.model_dump())
    # Возвращаем красивое сообщение
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}


@app.get("/feedbacks")
async def get_all_feedbacks():
    """Возвращает список всех сохраненных отзывов."""
    return {"feedbacks": feedback_storage.feedbacks_db}

