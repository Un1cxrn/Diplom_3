from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators
from selenium.webdriver.support import expected_conditions as EC


class OrderFeedPage(BasePage):
    def open_order_feed(self):
        self.open("https://stellarburgers.education-services.ru/feed")

    def get_total_orders(self):
        self.wait.until(EC.presence_of_element_located(OrderFeedLocators.TOTAL_ORDERS))
        return int(self.get_text(OrderFeedLocators.TOTAL_ORDERS))

    def get_today_orders(self):
        self.wait.until(EC.presence_of_element_located(OrderFeedLocators.TODAY_ORDERS))
        return int(self.get_text(OrderFeedLocators.TODAY_ORDERS))

    def get_in_progress_orders(self):
        return self.driver.find_elements(*OrderFeedLocators.IN_PROGRESS_ORDERS)

    def get_in_progress_orders_text(self):
        self.wait.until(
            EC.presence_of_element_located(OrderFeedLocators.IN_PROGRESS_ORDERS)
        )
        return [el.text for el in self.get_in_progress_orders()]