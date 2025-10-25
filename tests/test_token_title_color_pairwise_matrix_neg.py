import pytest
import string
from utils.api import post
from utils.config import FAVORITES_ENDPOINT, VALID_COLORS, LETTERS, CYRILLIC_LETTERS, ALL_VALID_CHARS, PUNCTUATION, DIGITS, SPECIAL_CHARS, LETTERS_LOWERCASE

@pytest.mark.parametrize(
    "title,color,token_present,expected_status",
    [
        (PUNCTUATION, "", True, 400),   #11
        (PUNCTUATION, "INVALID_COLOR", True, 400), #11
        (LETTERS, "blue", True, 400), #12
        (SPECIAL_CHARS, "red", True, 400), #18
        ("123456", "red", False, 401), #13
        (ALL_VALID_CHARS, "invalid_color", False, 401), #14
        ("123456", "BLUE", False, 401), #15
        ("@#$%^", "RED", False, 401), #16
        (PUNCTUATION, "blue", False, 401), #19
        (LETTERS, "", False, 401), #20
        (SPECIAL_CHARS, "", False, 401), #21
        (ALL_VALID_CHARS, "", False, 401), #22
        (SPECIAL_CHARS, "INVALID_COLOR", False, 401), #23
    ]
)
def test_create_favorite_title_color(session_token, title, color, token_present, expected_status):
    payload = {
        "title": title,
        "lat": 55.0,
        "lon": 37.0,
    }
    
    if color:
        payload["color"] = color
    
    cookies = session_token if token_present else None
    
    response = post(FAVORITES_ENDPOINT, data=payload, cookies=cookies)
    assert response.status_code == expected_status
    if expected_status == 400:
        assert "error" in response.json()
