# Автотесты (ТПО, ЛР9)

Автотесты из предыдущих лабораторных работ, запускаемые в GitHub Actions при каждом push в `main`.

| Каталог | Что тестируется | Инструменты |
|---|---|---|
| `tests/unit` | класс `Calculator` (`src/calculator.py`) | pytest, параметризация |
| `tests/api`  | REST API JSONPlaceholder `/users` | requests, pytest |
| `tests/ui`   | форма обратной связи (`app/contact.html`), Page Object | Selenium WebDriver, headless Chrome |

Локальный запуск:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest
```

Конфигурация CI: `.github/workflows/run-tests.yml`.
