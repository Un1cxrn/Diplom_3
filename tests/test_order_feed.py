import allure
import time
from selenium.webdriver.common.by import By

from pages.main_page import MainPage
from pages.order_page import OrderFeedPage
from locators.order_feed_locators import OrderFeedLocators


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Счётчик «Выполнено за всё время» увеличивается при новом заказе")
    @allure.story("Счётчики ленты")
    def test_total_orders_increases(self, driver, registered_user):
        feed_page = OrderFeedPage(driver)
        with allure.step("Открыть ленту заказов и запомнить счётчик"):
            feed_page.open_order_feed()
            initial = feed_page.get_total_orders()

        with allure.step("Авторизоваться и создать заказ"):
            main_page = MainPage(driver)
            main_page.open_main()
            main_page.login(registered_user["email"], registered_user["password"])
            main_page.add_ingredient()
            main_page.click_checkout()
            main_page.get_order_number()

        with allure.step("Открыть ленту заказов и проверить увеличение счётчика"):
            feed_page.open_order_feed()
            new_value = feed_page.get_total_orders()
            assert new_value > initial

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается при новом заказе")
    @allure.story("Счётчики ленты")
    def test_today_orders_increases(self, driver, registered_user):
        feed_page = OrderFeedPage(driver)
        with allure.step("Открыть ленту заказов и запомнить счётчик"):
            feed_page.open_order_feed()
            initial = feed_page.get_today_orders()

        with allure.step("Авторизоваться и создать заказ"):
            main_page = MainPage(driver)
            main_page.open_main()
            main_page.login(registered_user["email"], registered_user["password"])
            main_page.add_ingredient()
            main_page.click_checkout()
            main_page.get_order_number()

        with allure.step("Открыть ленту заказов и проверить увеличение счётчика"):
            feed_page.open_order_feed()
            new_value = feed_page.get_today_orders()
            assert new_value > initial

    @allure.title("Номер заказа появляется в разделе «В работе»")
    @allure.story("Заказы в работе")
    def test_order_in_progress(self, driver, registered_user):
        feed_page = OrderFeedPage(driver)
        with allure.step("Авторизоваться и создать заказ"):
            main_page = MainPage(driver)
            main_page.open_main()
            main_page.login(registered_user["email"], registered_user["password"])
            main_page.add_ingredient()
            main_page.click_checkout()
            order_number = main_page.get_order_number()

        with allure.step("Открыть ленту заказов"):
            feed_page.open_order_feed()

        with allure.step("Дождаться появления номера заказа в разделе «В работе»"):
            deadline = time.time() + 20
            found = False
            while time.time() < deadline:
                items = feed_page.find_elements(OrderFeedLocators.IN_PROGRESS_ORDERS)
                if any(int(order_number) == int(item.text) for item in items if item.text.isdigit()):
                    found = True
                    break
                time.sleep(1)
            assert found, f"Номер заказа {order_number} не появился в разделе «В работе»"

        with allure.step("Проверить, что номер есть в списке"):
            in_progress = feed_page.get_in_progress_orders_text()
            assert any(int(order_number) == int(item) for item in in_progress if item.isdigit())