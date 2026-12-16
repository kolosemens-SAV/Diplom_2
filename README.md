# Автотесты API Stellar Burgers

## Структура проекта

- `api/` — клиенты для эндпоинтов (`user_api.py`, `order_api.py`)
- `helpers/` — генераторы тестовых данных (`data_generator.py`)
- `tests/` — тесты (`test_create_user.py`, `test_login.py`, `test_create_order.py`)
- `conftest.py` — фикстуры pytest
- `config.py` — базовая конфигурация (`BASE_URL`)
- `pytest.ini` — настройки pytest и Allure

## Установка

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
# или
.venv\Scripts\activate      # Windows

pip3 install -r requirements.txt