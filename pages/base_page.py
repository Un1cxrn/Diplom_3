import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    @allure.step("Открыть URL: {url}")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Найти элемент: {locator}")
    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Найти все элементы: {locator}")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Дождаться исчезновения оверлея")
    def wait_overlay_gone(self):
        self.wait.until(
            EC.invisibility_of_element_located(
                (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")
            )
        )

    @allure.step("Кликнуть по элементу: {locator}")
    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получить текст элемента: {locator}")
    def get_text(self, locator):
        return self.find(locator).text

    @allure.step("Дождаться появления элемента: {locator}")
    def wait_presence(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Дождаться исчезновения элемента: {locator}")
    def wait_invisibility(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Выполнить JS-скрипт")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    @allure.step("Дождаться условия")
    def wait_until(self, condition):
        return self.wait.until(condition)