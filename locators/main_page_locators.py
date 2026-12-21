from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

class MainPageLocators:
    LOGIN_BUTTON = (By.XPATH, '//*[@id="root"]/div/main/section[2]/div/button')
    ACCOUNT_BUTTON = (By.XPATH, '//*[@id="root"]/div/header/nav/a/p')


class ConstructorPageLocators:
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")
    BUNS_SECTION = (By.XPATH, "//h2[text()='Булки']")
    SAUCES_SECTION = (By.XPATH, "//h2[text()='Соусы']")
    FILLINGS_SECTION = (By.XPATH, "//h2[text()='Начинки']")
    CONSTRUCTOR_TAB = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_TAB = (By.XPATH, "//a[contains(@href, '/feed')] | //p[text()='Лента заказов'] | //span[text()='Лента заказов']")
    INGREDIENT_CARD = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient')]")
    MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal')]")
    ADD_INGREDIENT_BUTTON = (By.XPATH, "//button[text()='Добавить']")
    MODAL_CLOSE = (By.XPATH, "//div[contains(@class, 'Modal_modal')]//button[contains(@class, 'close')] | //div[contains(@class, 'Modal_modal')]//*[local-name()='svg']")
    INGREDIENT_COUNTER = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient')]//p[contains(@class, 'counter')]")
    CONSTRUCTOR_AREA = (By.XPATH, "//section[contains(@class, 'BurgerConstructor')] | //div[contains(@class, 'BurgerConstructor')]")
    CHECKOUT_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER_MODAL = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, '//*[@id="root"]/div/main/div/form/fieldset[1]/div/div/input')
    PASSWORD_INPUT = (By.XPATH, '//*[@id="root"]/div/main/div/form/fieldset[2]/div/div/input')
    LOGIN_BUTTON = (By.XPATH, '//*[@id="root"]/div/main/div/form/button')


class AccountPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    LOGO = (By.XPATH, '//header//a')
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")