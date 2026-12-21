import random
import string


def generate_email():
    return f"{generate_random_string()}@example.com"


def generate_password():
    return generate_random_string()


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))