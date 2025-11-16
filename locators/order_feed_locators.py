# locators/order_feed_locators.py

from selenium.webdriver.common.by import By

# Номер созданного заказа в истории и ленте
NUMBERS_HISTORY_ORDER = (By.XPATH, '//*[contains(@class,"OrderHistory_textBox__")]//*[contains(@class,"text_type_digits-default")]')

# Окно информации о заказе
INFO_ORDER = (By.XPATH, '//*[contains(@class,"Modal_orderBox__")]')

# Количество Выполнено за всё время
ALL_TIME_ORDERS = (By.XPATH, '//*[contains(text(),"Выполнено за все время")]/..//*[contains(@class,"OrderFeed_number__")]')

# Количество Выполнено за сегодня
DAY_ORDERS = (By.XPATH, '//*[contains(text(),"Выполнено за сегодня")]/..//*[contains(@class,"OrderFeed_number__")]')

# Номер созданного заказа в окне информации о заказе
NUMBER_INFO_ORDER = (By.XPATH, '//h2[contains(@class,"Modal_modal__title") and contains(@class,"text_type_digits-large")]')

# Все номера заказов в разделе В работе (ИСПРАВЛЕНО)
ORDERS_IN_WORK = (By.XPATH, '//p[contains(text(),"В работе:")]/following-sibling::ul[1]')

# Все текущие заказы готовы!
ALL_ORDERS_READY = (By.XPATH, '//*[contains(text(),"Все текущие заказы готовы!")]')

# Список заказов в ленте
ORDERS_LIST = (By.XPATH, '//*[contains(@class,"OrderFeed_orderList__")]//*[contains(@class,"OrderHistory_textBox__")]')

# Заказ в ленте (первый в списке)
FIRST_ORDER_IN_FEED = (By.XPATH, '//*[contains(@class,"OrderFeed_orderList__")]//*[contains(@class,"OrderHistory_textBox__")][1]')

# Статус заказа в ленте
ORDER_STATUS = (By.XPATH, '//*[contains(@class,"OrderHistory_orderStatus__")]')

# Альтернативный локатор для заказов в работе (если основной не сработает)
ORDERS_IN_WORK_ALTERNATIVE = (By.XPATH, '//ul[contains(@class,"OrderFeed_orderList__cBvyi") and not(contains(@class,"OrderFeed_orderListReady__"))]')

# Раздел готовых заказов
ORDERS_READY = (By.XPATH, '//ul[contains(@class,"OrderFeed_orderListReady__")]')