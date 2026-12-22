import allure
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators
from constants import BASE_URL


class OrderFeedPage(BasePage):
    @allure.step("Открыть ленту заказов")
    def open_order_feed(self):
        self.open(BASE_URL + "/feed")

    @allure.step("Получить счётчик «Выполнено за всё время»")
    def get_total_orders(self):
        self.wait_presence(OrderFeedLocators.TOTAL_ORDERS)
        return int(self.get_text(OrderFeedLocators.TOTAL_ORDERS))

    @allure.step("Получить счётчик «Выполнено за сегодня»")
    def get_today_orders(self):
        self.wait_presence(OrderFeedLocators.TODAY_ORDERS)
        return int(self.get_text(OrderFeedLocators.TODAY_ORDERS))

    @allure.step("Получить список заказов в работе")
    def get_in_progress_orders(self):
        return self.find_elements(OrderFeedLocators.IN_PROGRESS_ORDERS)

    @allure.step("Получить тексты заказов в работе")
    def get_in_progress_orders_text(self):
        self.wait_presence(OrderFeedLocators.IN_PROGRESS_ORDERS)
        return [el.text for el in self.get_in_progress_orders()]