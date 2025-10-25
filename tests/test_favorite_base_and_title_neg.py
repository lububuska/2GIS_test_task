import pytest
from utils.api import post
from utils.config import FAVORITES_ENDPOINT
from utils.helpers import random_string
import string

@pytest.mark.parametrize("length", [1000, 1020])
def test_create_favorite_title_too_long(session_token, length):
    title = random_string(length)
    payload = {"title": title, "lat": 55.0, "lon": 37.0}

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 400, "Ожидался статус 400 Bad Request"
    assert "error" in response.json(), "Ожидалась ошибка в ответе"


def test_create_favorite_empty_title(session_token):
    payload = {"title": "", "lat": 55.0, "lon": 37.0}
    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 400
    assert "error" in response.json()


def test_create_favorite_missing_title(session_token):
    payload = {"lat": 55.0, "lon": 37.0}
    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 400
    assert "error" in response.json()


def test_create_favorite_with_extra_field(session_token):
    payload = {"title": "Test place", "lat": 55.0, "lon": 37.0, "country": "Moscow"}
    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 400
    assert "error" in response.json()
