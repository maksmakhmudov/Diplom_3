from selenium.webdriver.common.by import By

# Ссылка Восстановить пароль
BUTTON_LINK_FORGOT_PASSWORD = (By.XPATH, '//a[@href="/forgot-password"]')

# Кнопка Восстановить
BUTTON_FORGOT_PASSWORD = (By.XPATH, '//button[text()="Восстановить"]')

# Поле Email
FIELD_EMAIL = (By.XPATH, '//*[contains(text(),"Email")]/parent::*/input')

# Кнопка Сохранить
BUTTON_SAVE = (By.XPATH, '//button[text()="Сохранить"]')

# Поле Пароль
FIELD_PASSWORD = (By.XPATH, '//*[contains(text(),"Пароль")]/parent::*/input')

# Кнопка Показать пароль
SHOW_PASSWORD = (By.CLASS_NAME, 'input__icon-action')

# Кнопка Войти
BUTTON_LOGIN = (By.XPATH, '//button[text()="Войти"]')

# Заголовок страницы Вход
LOGIN_HEADER = (By.XPATH, '//h2[text()="Вход"]')

# Ссылка Зарегистрироваться
REGISTER_LINK = (By.XPATH, '//a[@href="/register"]')