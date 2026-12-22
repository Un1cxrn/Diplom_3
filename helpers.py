import time


def generate_email():
    current_time = int(time.time())
    return f'aleksei_stepanov_57_{current_time}@yandex.ru'


def generate_password():
    return '123456'