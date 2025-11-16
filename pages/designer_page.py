# pages/designer_page.py

import allure
from selenium.webdriver import ActionChains

from locators.base_page_locators import *
from locators.order_feed_locators import *
from locators.profile_page_locators import *
from pages.base_page import BasePage


class DesignerPage(BasePage):

    @allure.step("Нажать на ингредиент")
    def click_ingredient(self):
        self.find_clickable_element(ELEMENT_INGREDIENT).click()
        self.wait_invisibility_element(LOADER_OVERLAY)

    @allure.step("Закрыть детали ингредиента")
    def click_close_info_ingredient(self):
        self.find_clickable_element(BUTTON_CLOSE_INFO_INGREDIENT).click()

    @allure.step("Перенос ингредиента в Заказ")
    def move_ingredient_to_order(self):
        ingredient = self.find_clickable_element(ELEMENT_INGREDIENT)
        order = self.find_clickable_element(SPACE_ORDER)
        self.drag_and_drop(ingredient, order)

    @allure.step("Нажать кнопку Оформить заказ")
    def click_place_order(self):
        self.find_clickable_element(BUTTON_PLACE_ORDER).click()
        self.wait_invisibility_element(LOADER_OVERLAY)

    @allure.step("Нажать кнопку Закрыть окно Заказ создан")
    def click_close_place_order(self):
        self.find_clickable_element(BUTTON_CLOSE_WINDOW_START_ORDER).click()

    @allure.step("Создание заказа")
    def create_order(self):
        self.open_base_page()
        self.move_ingredient_to_order()
        self.click_place_order()
        
        self.wait_invisibility_element(LOADER_OVERLAY)
        
        element = self.find_clickable_element(NUMBER_INFO_ORDER)
        new_number_order = element.text.strip()
        
        self.click_close_place_order()
        return new_number_order

    @allure.step("Ожидание кнопки Войти в аккаунт")
    def check_button_login_account(self):
        return self.find_clickable_element(BUTTON_LOGIN_ACCOUNT)

    @allure.step("Ожидание Список ленты заказов")
    def check_list_order(self):
        return self.find_clickable_element(LIST_ORDER_FEED)

    @allure.step("Ожидание Детали ингредиента")
    def check_info_ingredient(self):
        return self.find_clickable_element(INFO_INGREDIENT)

    @allure.step("Ожидание окна Заказ создан - Ваш заказ начали готовить")
    def check_window_start_order(self):
        return self.find_clickable_element(WINDOW_START_ORDER)