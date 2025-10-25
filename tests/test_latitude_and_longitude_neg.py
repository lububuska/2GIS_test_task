import pytest
from utils.api import post
from utils.config import FAVORITES_ENDPOINT

@pytest.mark.parametrize("lon", [-181, 181, "invalid"])
def test_create_favorite_invalid_lon(session_token, lon):
    payload = {"title": "Test place", "lat": 55.0, "lon": lon}
    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 400
    assert "error" in response.json()


@pytest.mark.parametrize("lat", [-91, 91, "invalid"])
def test_create_favorite_invalid_lat(session_token, lat):
    payload = {"title": "Test place", "lat": lat, "lon": 37.0}
    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 400
    assert "error" in response.json()
