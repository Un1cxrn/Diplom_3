import pytest
import requests
from selenium import webdriver

from helpers import generate_email, generate_password

BASE_URL = "https://stellarburgers.education-services.ru"


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    else:
        driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def registered_user():
    email = generate_email()
    password = generate_password()
    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json={"email": email, "password": password, "name": "Булка"},
    )
    assert response.status_code == 200, response.text
    return {"email": email, "password": password}