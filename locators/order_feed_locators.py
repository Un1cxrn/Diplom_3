from selenium.webdriver.common.by import By


class OrderFeedLocators:
    ORDER_FEED_TAB = (By.XPATH, "//a[contains(@href, '/feed')] | //p[text()='Лента заказов'] | //span[text()='Лента заказов']")
    TOTAL_ORDERS = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number')])[1]")
    TODAY_ORDERS = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number')])[2]")
    IN_PROGRESS_ORDERS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]/li")
    ORDER_NUMBER = (By.XPATH, "//p[contains(@class, 'OrderFeed_orderNumber')]")