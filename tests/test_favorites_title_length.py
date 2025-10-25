import pytest
import random
from utils.api import post
from utils.config import FAVORITES_ENDPOINT
from utils.helpers import random_string


def test_create_favorite_title_length_1(session_token):
    payload = {
        "title": "A",
        "lat": 55.751244,
        "lon": 37.618423
    }

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 200

    json_data = response.json()
    assert json_data["title"] == payload["title"]


def test_create_favorite_title_length_random(session_token):
    length = random.randint(2, 998)
    title = random_string(length)
    payload = {
        "title": title,
        "lat": 55.751244,
        "lon": 37.618423
    }

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 200

    json_data = response.json()
    assert json_data["title"] == title
    assert 2 <= len(json_data["title"]) <= 998


def test_create_favorite_title_length_999(session_token):
    title = random_string(999)
    payload = {
        "title": title,
        "lat": 55.751244,
        "lon": 37.618423
    }

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 200

    json_data = response.json()
    assert json_data["title"] == title
    assert len(json_data["title"]) == 999
