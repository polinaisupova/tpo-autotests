"""Позитивные и негативные UI-сценарии формы обратной связи (ЛР4)."""
import pathlib

import pytest

SHOTS = pathlib.Path(__file__).resolve().parents[2] / "screenshots"

VALID = dict(name="Полина", email="polina@example.com", phone="+79991234567",
             topic="question", message="Здравствуйте! Хочу уточнить сроки доставки заказа.",
             consent=True)


def test_positive_all_fields_valid(contact_page):
    """Все поля заполнены валидными данными -> сообщение об успешной отправке."""
    contact_page.fill_form(**VALID).submit()
    assert contact_page.success_text() == "Спасибо, Полина! Ваше сообщение отправлено."
    contact_page.screenshot(SHOTS / "positive.png")


def test_negative_empty_required_name(contact_page):
    """Пустое обязательное поле «Имя» -> текст ошибки, форма не отправлена."""
    data = dict(VALID, name="")
    contact_page.fill_form(**data).submit()
    assert contact_page.error_text("name") == "Обязательное поле"
    assert not contact_page.is_success_shown()
    contact_page.screenshot(SHOTS / "negative_empty_name.png")


# Правила из таблицы принятия решений (R2–R9): одно невалидное условие -> своя ошибка
@pytest.mark.parametrize("field, value, expected_error", [
    ("email", "", "Обязательное поле"),
    ("email", "polina.example.com", "Некорректный e-mail"),
    ("name", "П", "Имя: от 2 до 60 букв"),
    ("phone", "89991234567", "Телефон в формате +7XXXXXXXXXX"),
    ("topic", "", "Выберите тему обращения"),
    ("message", "", "Обязательное поле"),
    ("message", "Привет", "Сообщение должно содержать не менее 10 символов"),
    ("consent", False, "Необходимо согласие на обработку данных"),
], ids=["R2-email-empty", "R3-email-format", "R4-name-short", "R5-phone-format",
        "R6-topic-empty", "R7-message-empty", "R8-message-short", "R9-no-consent"])
def test_negative_decision_table(contact_page, field, value, expected_error):
    data = dict(VALID, **{field: value})
    contact_page.fill_form(**data).submit()
    assert contact_page.error_text(field) == expected_error
    assert not contact_page.is_success_shown()


def test_negative_all_empty(contact_page):
    """R10: пустая форма -> ошибки у всех обязательных полей."""
    contact_page.submit()
    for field in ("name", "email", "topic", "message", "consent"):
        assert contact_page.error_text(field) != ""
    assert contact_page.error_text("phone") == ""
    contact_page.screenshot(SHOTS / "negative_all_empty.png")


def test_optional_phone_can_be_empty(contact_page):
    """R1': телефон не обязателен -> форма отправляется без него."""
    contact_page.fill_form(**dict(VALID, phone="")).submit()
    assert "Ваше сообщение отправлено" in contact_page.success_text()
