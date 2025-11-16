import allure
from selenium.webdriver.common.by import By

from locators.order_feed_locators import *
from locators.profile_page_locators import *
from pages.base_page import BasePage


class OrderFeedPage(BasePage):

    @allure.step("Нажать на заказ в истории")
    def click_order_in_history(self):
        self.find_clickable_element(NUMBERS_HISTORY_ORDER).click()

    @allure.step("Нажать кнопку История заказов")
    def click_order_history(self):
        self.find_clickable_element(BUTTON_ORDER_HISTORY).click()

    @allure.step("Получить номер последнего заказа из История заказов")
    def get_last_order_history(self):
        elements = self.find_all_elements(NUMBERS_HISTORY_ORDER)
        return elements[-1].text if elements else ""

    @allure.step("Проверить существование номера заказа в Ленте заказов")
    def get_check_number_order(self, order_number):
        # Нормализуем номер заказа - убираем ведущие нули
        normalized_order = order_number.lstrip('0')
        return self.find_clickable_element(
            (By.XPATH, f'//*[contains(@class,"OrderHistory_textBox__")]//*[contains(@class,"text_type_digits-default") and contains(text(),"{normalized_order}")]')
        )

    @allure.step("Ожидание Окно информации о заказе")
    def check_window_info_order(self):
        return self.find_clickable_element(INFO_ORDER)

    @allure.step("Получить все номера заказов в разделе В работе")
    def get_all_orders_in_work(self):
        """Возвращает список нормализованных номеров заказов в разделе 'В работе'"""
        orders_text = self.get_text(ORDERS_IN_WORK)
        order_numbers = orders_text.split('\n')
        return [num.lstrip('0') for num in order_numbers]

    @allure.step("Проверить наличие заказа в разделе В работе")
    def check_order_in_work_section(self, order_number):
        """Проверяет наличие нормализованного номера заказа в разделе 'В работе'"""
        normalized_order = order_number.lstrip('0')
        orders_in_work = self.get_all_orders_in_work()
        return normalized_order in orders_in_work