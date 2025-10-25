import time
from utils.api import post
from utils.config import AUTH_TOKENS_ENDPOINT, FAVORITES_ENDPOINT

def test_get_session_token():
    response = post(AUTH_TOKENS_ENDPOINT)

    assert response.status_code == 200, "Ожидался статус 200 OK"

    set_cookie = response.headers.get("Set-Cookie")
    assert set_cookie, "Отсутствует заголовок Set-Cookie"

    assert "token=" in set_cookie, "Не найден токен в Set-Cookie"
    assert "Max-Age=2" in set_cookie, "Отсутствует параметр Max-Age=2"
    assert "HttpOnly" in set_cookie, "Отсутствует флаг HttpOnly"


def test_token_valid_for_2000ms(session_token):
    payload = {
        "title": "Test place",
        "lat": 55.751244,
        "lon": 37.618423
    }

    # session_token теперь словарь вида {"token": "..."}
    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)

    assert response.status_code == 200, "Ожидался статус 200 при валидном токене"
    json_data = response.json()

    for field in ("id", "title", "lat", "lon", "color", "created_at"):
        assert field in json_data, f"В ответе отсутствует поле {field}"


def test_token_expires_after_2000ms(session_token):
    time.sleep(2.5)

    payload = {
        "title": "Expired token test",
        "lat": 55.0,
        "lon": 37.0,
        "color": "blue"
    }

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)

    assert response.status_code == 401, "Ожидался статус 401 для просроченного токена"
