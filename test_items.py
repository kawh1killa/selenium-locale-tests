import time
from selenium.webdriver.common.by import By

link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"

def test_add_to_basket_button_present(browser):
    """
    Тест проверяет, что на странице товара присутствует кнопка 'Add to basket' / 'Добавить в корзину' и т.п.
    Название теста соответствует заданию (не generic test_something).
    """
    browser.get(link)
    # pause to visually check language on the page (requirement of the task)
    time.sleep(30)

    # селектор уникален для этой страницы (класс .btn-add-to-basket используется на шаге курса)
    add_button = browser.find_element(By.CSS_SELECTOR, ".btn-add-to-basket")
    assert add_button is not None, "Кнопка добавления в корзину не найдена на странице товара"