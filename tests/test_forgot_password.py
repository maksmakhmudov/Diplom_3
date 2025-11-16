# tests/test_forgot_password.py

import allure

from locators.login_page_locators import *
from pages.login_page import LoginPage
from urls import *
from data import BASE_EMAIL

@allure.suite("Восстановление пароля")
class TestForgotPassword:

    @allure.title('Тест переход по клику на «Восстановить пароль»')
    def test_link_forgot_password_is_opened_forgot_password_page(self, driver):
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.click_link_forgot_password()
        assert login_page.check_button_forgot_password() and login_page.get_current_url() == FORGOT_PASSWORD_PAGE_URL

    @allure.title('Тест ввод почты и клик по кнопке «Восстановить»')
    def test_enter_email_and_click_button_forgot_password(self, driver):
        login_page = LoginPage(driver)
        login_page.open_forgot_password_page()
        login_page.send_email(BASE_EMAIL)
        login_page.click_button_forgot_password()
        assert login_page.check_button_save() and login_page.get_current_url() == RESET_PASSWORD_PAGE_URL

    @allure.title('Тест клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его')
    def test_click_show_password_is_active_input(self, driver):
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.click_show_password()
        assert login_page.get_type_input(FIELD_PASSWORD) == "text"