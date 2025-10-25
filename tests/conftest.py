import pytest
from utils.api import post
from utils.config import AUTH_TOKENS_ENDPOINT

# здесь я вынесла в фикстуру получение сессионного токена, потому что в дальнейшем этот запрос необходимо 
# будет делать всегда и нет смысла дублировать постоянно код

@pytest.fixture
def session_token():
    response = post(AUTH_TOKENS_ENDPOINT)
    set_cookie = response.headers.get("Set-Cookie")
    
    # сразу извлекаю токен из заголовка
    token_value = None
    if set_cookie and "token=" in set_cookie:
        token_value = set_cookie.split("token=")[1].split(";")[0]
    
    return {"token": token_value}
