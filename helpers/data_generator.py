import random
import string


def generate_random_email():
    """Генерирует случайный email."""
    return f"test_{''.join(random.choices(string.ascii_lowercase, k=8))}@yandex.ru"


def generate_random_name():
    """Генерирует случайное имя."""
    return ''.join(random.choices(string.ascii_lowercase, k=6))