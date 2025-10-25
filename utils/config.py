import string

BASE_URL = "https://regions-test.2gis.com"
AUTH_TOKENS_ENDPOINT = f"{BASE_URL}/v1/auth/tokens"
FAVORITES_ENDPOINT = f"{BASE_URL}/v1/favorites"
VALID_COLORS = ["BLUE", "GREEN", "RED", "YELLOW"]
LATIN_LETTERS = string.ascii_letters
CYRILLIC_LETTERS = "".join([chr(i) for i in range(0x0410, 0x044F + 1)])
LETTERS = LATIN_LETTERS + CYRILLIC_LETTERS
ALL_VALID_CHARS = LETTERS + string.digits + string.punctuation + " "
PUNCTUATION = ",;:.…?!–(){}[]"""
DIGITS = string.digits
SPECIAL_CHARS = "~`@&^#$¢¡™£∞%¶ªº-_=+≠|\/æ<>≤≥÷"
LETTERS_LOWERCASE = LETTERS.lower()