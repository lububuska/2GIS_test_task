import pytest
from utils.api import post
from utils.config import FAVORITES_ENDPOINT
from utils.config import VALID_COLORS
from utils.config import LETTERS
from utils.config import ALL_VALID_CHARS
from utils.helpers import generate_string

@pytest.mark.parametrize("color", VALID_COLORS)
def test_create_favorite_title_letters_only(session_token, color):
    #title содержит только буквы (латиница и/или кириллица)
    #color передан из VALID_COLORS

    title = generate_string(LETTERS, length=10)
    payload = {
        "title": title,
        "lat": 55.0,
        "lon": 37.0,
        "color": color
    }

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["title"] == title
    assert json_data["color"] == color


@pytest.mark.parametrize("color", VALID_COLORS)
def test_create_favorite_title_all_valid_chars(session_token, color):
    #title содержит любые допустимые символы
    #color передан из VALID_COLORS

    title = generate_string(ALL_VALID_CHARS, length=15)
    payload = {
        "title": title,
        "lat": 55.0,
        "lon": 37.0,
        "color": color
    }

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["title"] == title
    assert json_data["color"] == color
