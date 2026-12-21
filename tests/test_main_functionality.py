import allure
import pytest

from pages.main_page import MainPage
from locators.main_page_locators import ConstructorPageLocators

@allure.feature("Основная функциональность")
class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    @allure.story("Навигация")
    def test_go_to_constructor(self, driver):
        page = MainPage(driver)
        with allure.step("Открыть главную страницу"):
            page.open_main()
        with allure.step("Кликнуть на «Конструктор»"):
            page.click_constructor_tab()
        with allure.step("Проверить, что открыт конструктор"):
            assert page.find(ConstructorPageLocators.CONSTRUCTOR_TAB).is_displayed()

    @allure.title("Переход по клику на «Лента заказов»")
    @allure.story("Навигация")
    def test_go_to_order_feed(self, driver):
        page = MainPage(driver)
        with allure.step("Открыть главную страницу"):
            page.open_main()
        with allure.step("Кликнуть на «Лента заказов»"):
            page.click_order_feed_tab()
        with allure.step("Проверить, что открыта лента заказов"):
            assert "feed" in driver.current_url

    @allure.title("Клик на ингредиент открывает всплывающее окно")
    @allure.story("Всплывающее окно ингредиента")
    def test_ingredient_modal_opens(self, driver):
        page = MainPage(driver)
        with allure.step("Открыть главную страницу"):
            page.open_main()
        with allure.step("Кликнуть на ингредиент"):
            page.click_first_ingredient()
        with allure.step("Проверить, что модальное окно отображается"):
            assert page.is_modal_displayed()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    @allure.story("Всплывающее окно ингредиента")
    def test_ingredient_modal_closes(self, driver):
        page = MainPage(driver)
        with allure.step("Открыть главную страницу"):
            page.open_main()
        with allure.step("Кликнуть на ингредиент"):
            page.click_first_ingredient()
        with allure.step("Закрыть модальное окно"):
            page.close_modal()
        with allure.step("Дождаться исчезновения модального окна"):
            page.wait_modal_closed()
        with allure.step("Проверить, что модальное окно скрыто"):
            assert not page.is_modal_displayed()

    @allure.title("Счётчик ингредиента увеличивается при добавлении")
    @allure.story("Счётчик ингредиента")
    def test_ingredient_counter_increases(self, driver):
        page = MainPage(driver)
        with allure.step("Открыть главную страницу"):
            page.open_main()
        with allure.step("Запомнить начальное значение счётчика"):
            initial = page.get_ingredient_counter()
        with allure.step("Перетащить ингредиент в конструктор"):
            page.drag_first_ingredient_to_constructor()
        with allure.step("Проверить, что счётчик увеличился"):
            page.wait.until(lambda d: page.get_ingredient_counter() != initial)
            assert page.get_ingredient_counter() != initial