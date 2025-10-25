import pytest
from utils.api import post
from utils.config import FAVORITES_ENDPOINT

@pytest.mark.parametrize("lon", [-180, 180])
def test_create_favorite_with_lon_bounds(session_token, lon):
    payload = {
        "title": f"Place lon {lon}",
        "lat": 0.0,
        "lon": lon
    }

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["lon"] == lon
    assert json_data["lat"] == payload["lat"]
    assert json_data["title"] == payload["title"]


@pytest.mark.parametrize("lat", [-90, 90])
def test_create_favorite_with_lat_bounds(session_token, lat):
    payload = {
        "title": f"Place lat {lat}",
        "lat": lat,
        "lon": 0.0
    }

    response = post(FAVORITES_ENDPOINT, data=payload, cookies=session_token)
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["lat"] == lat
    assert json_data["lon"] == payload["lon"]
    assert json_data["title"] == payload["title"]
