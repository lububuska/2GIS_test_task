import random
import string

def random_string(length):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    
def generate_string(char_set, length=10):
    return ''.join(random.choice(char_set) for _ in range(length))