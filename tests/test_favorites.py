import re
import pytest
from utils.api import post
from utils.config import FAVORITES_ENDPOINT

def test_create_favorite_with_required_fields(session_token):
    payload = {
        "title": "Test Place",
        "lat": 55.751244,
        "lon": 37.618423
    }

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 200, "Ожидался статус 200 OK"

    json_data = response.json()
    for field in ("id", "title", "lat", "lon", "color", "created_at"):
        assert field in json_data, f"В ответе отсутствует поле {field}"

    assert json_data["title"] == payload["title"]
    assert json_data["lat"] == payload["lat"]
    assert json_data["lon"] == payload["lon"]
    assert json_data["color"] is None


@pytest.mark.parametrize("color", ["BLUE", "GREEN", "RED", "YELLOW"])
def test_create_favorite_with_optional_color(session_token, color):
    payload = {
        "title": f"Place {color}",
        "lat": 55.751244,
        "lon": 37.618423,
        "color": color
    }

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 200

    json_data = response.json()
    assert json_data["color"] == color
    assert json_data["title"] == payload["title"]


def test_favorite_id_monotonic(session_token):
    payload1 = {"title": "Place 1", "lat": 55.0, "lon": 37.0}
    payload2 = {"title": "Place 2", "lat": 56.0, "lon": 38.0}

    response1 = post(FAVORITES_ENDPOINT, data=payload1, cookies=session_token)
    id1 = response1.json()["id"]

    response2 = post(FAVORITES_ENDPOINT, data=payload2, cookies=session_token)
    id2 = response2.json()["id"]

    assert id2 > id1, f"ID должно возрастать: {id1} !< {id2}"
    
    print(response2.status_code)
    print(response2.text)



def test_created_at_format(session_token):
    payload = {"title": "Check created_at", "lat": 55.0, "lon": 37.0}

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    json_data = response.json()
    created_at = json_data.get("created_at")

    assert created_at, "Поле created_at отсутствует"

    pattern = r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}[+-]\d{2}:\d{2}"
    assert re.match(pattern, created_at), f"created_at имеет неверный формат: {created_at}"
