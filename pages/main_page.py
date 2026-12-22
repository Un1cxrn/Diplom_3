import allure
from pages.base_page import BasePage
from locators.main_page_locators import (
    MainPageLocators,
    ConstructorPageLocators,
    LoginPageLocators,
)
from constants import BASE_URL


class MainPage(BasePage):
    @allure.step("Открыть главную страницу")
    def open_main(self):
        self.open(BASE_URL + "/")

    @allure.step("Кликнуть на вкладку «Конструктор»")
    def click_constructor_tab(self):
        self.click(ConstructorPageLocators.CONSTRUCTOR_TAB)

    @allure.step("Кликнуть на вкладку «Лента заказов»")
    def click_order_feed_tab(self):
        self.click(ConstructorPageLocators.ORDER_FEED_TAB)

    @allure.step("Кликнуть на вкладку «Соусы»")
    def click_sauces_tab(self):
        self.click(ConstructorPageLocators.SAUCES_TAB)

    @allure.step("Кликнуть на вкладку «Начинки»")
    def click_fillings_tab(self):
        self.click(ConstructorPageLocators.FILLINGS_TAB)

    @allure.step("Кликнуть на вкладку «Булки»")
    def click_buns_tab(self):
        self.click(ConstructorPageLocators.BUNS_TAB)

    @allure.step("Кликнуть на первый ингредиент")
    def click_first_ingredient(self):
        self.click(ConstructorPageLocators.INGREDIENT_CARD)

    @allure.step("Проверить, отображается ли модальное окно")
    def is_modal_displayed(self):
        elements = self.find_elements(ConstructorPageLocators.MODAL)
        return any(el.is_displayed() for el in elements)

    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        self.click(ConstructorPageLocators.MODAL_CLOSE)
        self.wait_overlay_gone()

    @allure.step("Дождаться закрытия модального окна")
    def wait_modal_closed(self):
        self.wait_invisibility(ConstructorPageLocators.MODAL)

    @allure.step("Получить счётчик ингредиента")
    def get_ingredient_counter(self):
        return self.get_text(ConstructorPageLocators.INGREDIENT_COUNTER)

    @allure.step("Перетащить ингредиент в конструктор")
    def drag_first_ingredient_to_constructor(self):
        ingredient = self.find(ConstructorPageLocators.INGREDIENT_CARD)
        constructor_area = self.find(ConstructorPageLocators.CONSTRUCTOR_AREA)
        self.execute_script("""
            function simulateDragDrop(sourceNode, destinationNode) {
                var EVENT_TYPES = { DRAG_END: 'dragend', DRAG_START: 'dragstart', DROP: 'drop' };
                function createCustomEvent(type) {
                    var event = new CustomEvent("CustomEvent");
                    event.initCustomEvent(type, true, true, null);
                    event.dataTransfer = {
                        data: {},
                        setData: function(type, val) { this.data[type] = val; },
                        getData: function(type) { return this.data[type]; }
                    };
                    return event;
                }
                function dispatchEvent(node, type, event) {
                    if (node.dispatchEvent) { node.dispatchEvent(event); }
                    else if (node.fireEvent) { node.fireEvent('on' + type, event); }
                }
                var event = createCustomEvent(EVENT_TYPES.DRAG_START);
                dispatchEvent(sourceNode, EVENT_TYPES.DRAG_START, event);
                var dropEvent = createCustomEvent(EVENT_TYPES.DROP);
                dropEvent.dataTransfer = event.dataTransfer;
                dispatchEvent(destinationNode, EVENT_TYPES.DROP, dropEvent);
                var dragEndEvent = createCustomEvent(EVENT_TYPES.DRAG_END);
                dragEndEvent.dataTransfer = event.dataTransfer;
                dispatchEvent(sourceNode, EVENT_TYPES.DRAG_END, dragEndEvent);
            }
            simulateDragDrop(arguments[0], arguments[1]);
        """, ingredient, constructor_area)

    @allure.step("Добавить ингредиент")
    def add_ingredient(self):
        self.drag_first_ingredient_to_constructor()

    @allure.step("Нажать «Оформить заказ»")
    def click_checkout(self):
        self.click(ConstructorPageLocators.CHECKOUT_BUTTON)

    @allure.step("Получить номер заказа")
    def get_order_number(self):
        self.wait_until(
            lambda d: self.get_text(ConstructorPageLocators.ORDER_NUMBER_MODAL) != "9999"
        )
        return self.get_text(ConstructorPageLocators.ORDER_NUMBER_MODAL)

    @allure.step("Авторизоваться: {email}")
    def login(self, email, password):
        self.click(MainPageLocators.ACCOUNT_BUTTON)
        self.find(LoginPageLocators.EMAIL_INPUT).send_keys(email)
        self.find(LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        self.click(LoginPageLocators.LOGIN_BUTTON)
        self.wait_overlay_gone()