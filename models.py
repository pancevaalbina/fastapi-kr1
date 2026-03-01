# models.py
from pydantic import BaseModel, Field, field_validator
from typing import Optional
import re # Для регулярных выражений понадобится позже

# --- Задание 1.4: Модель User (простая) ---
class User(BaseModel):
    name: str
    id: int

# --- Задание 1.5: Модель UserWithAge (для проверки возраста) ---
class UserWithAge(BaseModel):
    name: str
    age: int

# --- Задание 2.1: Модель Feedback (простая) ---
class Feedback(BaseModel):
    name: str
    message: str

# --- Задание 2.2: Модель FeedbackWithValidation (с валидацией) ---
class FeedbackWithValidation(BaseModel):
    # Добавляем ограничения прямо в поля
    name: str = Field(..., min_length=2, max_length=50, description="Имя от 2 до 50 символов")
    message: str = Field(..., min_length=10, max_length=500, description="Сообщение от 10 до 500 символов")

    # Кастомный валидатор для поля 'message'
    @field_validator('message')
    @classmethod
    def check_forbidden_words(cls, v: str):
        # Список запрещенных слов (в нижнем регистре для проверки)
        forbidden_words = ['крингк', 'рофл', 'вайб']
        # Приводим сообщение к нижнему регистру и ищем совпадения
        message_lower = v.lower()
        for word in forbidden_words:
            # Используем регулярку, чтобы искать слова целиком, а не части слов
            # \b - это граница слова
            if re.search(rf'\b{word}\b', message_lower):
                raise ValueError('Использование недопустимых слов')
        return v # Если все ок, возвращаем исходное значение