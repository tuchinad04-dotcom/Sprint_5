import os
import random
import string


def generate_email():
    """Создаёт уникальный email в формате имя_фамилия_когорта_3цифры@домен."""
    cohort = os.getenv("COHORT", "999")
    digits = f"{random.randint(0, 999):03d}"
    return f"test_testov_{cohort}_{digits}@yandex.ru"


def generate_password(length=10):
    """Генерирует пароль не короче шести символов."""
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choice(alphabet) for _ in range(max(6, length)))


def get_test_credentials():
    """Возвращает существующую учётную запись из переменных окружения."""
    email = os.getenv("TEST_EMAIL")
    password = os.getenv("TEST_PASSWORD")
    if not email or not password:
        raise RuntimeError(
            "Для тестов входа задайте TEST_EMAIL и TEST_PASSWORD "
            "переменными окружения (учётная запись должна быть зарегистрирована)."
        )
    return email, password
