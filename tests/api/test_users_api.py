"""Автотесты REST API JSONPlaceholder на requests + pytest (повторяют тесты Postman-коллекции)."""
import re

import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
USER_ID = 1
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}


@pytest.fixture(scope="module")
def session():
    with requests.Session() as s:
        s.headers.update(HEADERS)
        yield s


@pytest.fixture(scope="module")
def response(session):
    return session.get(f"{BASE_URL}/users/{USER_ID}", timeout=10)


class TestGetUser:
    def test_status_code_is_200(self, response):
        assert response.status_code == 200

    def test_content_type_is_json(self, response):
        assert "application/json" in response.headers["Content-Type"]

    def test_response_time(self, response):
        assert response.elapsed.total_seconds() < 2

    def test_json_structure(self, response):
        user = response.json()
        assert set(user) == {"id", "name", "username", "email", "address", "phone", "website", "company"}
        assert {"street", "city", "zipcode", "geo"} <= set(user["address"])

    def test_field_values(self, response):
        user = response.json()
        assert user["id"] == USER_ID
        assert user["name"] == "Leanne Graham"
        assert re.fullmatch(r"[^@\s]+@[^@\s]+\.[a-z]+", user["email"], re.I)


def test_get_unknown_user_returns_404(session):
    response = session.get(f"{BASE_URL}/users/9999", timeout=10)
    assert response.status_code == 404
    assert response.json() == {}


def test_create_user(session):
    payload = {"name": "Polina Isupova", "username": "polina_i", "email": "polina@example.com"}
    response = session.post(f"{BASE_URL}/users", json=payload, timeout=10)
    assert response.status_code == 201
    body = response.json()
    assert isinstance(body["id"], int)
    for key, value in payload.items():
        assert body[key] == value


def test_update_user(session):
    payload = {"id": USER_ID, "name": "Polina Isupova", "username": "polina_i",
               "email": "polina.updated@example.com"}
    response = session.put(f"{BASE_URL}/users/{USER_ID}", json=payload, timeout=10)
    assert response.status_code == 200
    body = response.json()
    assert body == payload


@pytest.mark.parametrize("user_id", [1, 5, 10])
def test_existing_users_have_valid_email(session, user_id):
    response = session.get(f"{BASE_URL}/users/{user_id}", timeout=10)
    assert response.status_code == 200
    assert "@" in response.json()["email"]
