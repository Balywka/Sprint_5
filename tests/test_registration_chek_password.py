import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helpers import register_user, generate_email, generate_password
from data import TEST_NAME, SHORT_PASSWORD

def test_successful_registration(driver):
    # успешная регистрация валидные данные
    email = generate_email()
    password = generate_password()
    register_user(driver, email, password, TEST_NAME)

    # Выполняем вход
    driver.find_element(*Locators.INPUT_EMAIL_LOGIN).send_keys(email)
    driver.find_element(*Locators.INPUT_PASSWORD_LOGIN).send_keys(password)
    driver.find_element(*Locators.LOGIN_BUTTON_FORM).click()

    # Проверяем, что мы на главной + регистрация + вход успешны
    WebDriverWait(driver, 5).until(EC.url_to_be(Locators.PAGE_URL))
    assert driver.current_url == Locators.PAGE_URL


def test_register_with_short_password_shows_error(driver):
    #Ошибка при пароле короче 6 символов
    email = generate_email()
    short_password = SHORT_PASSWORD  # 5 символов
    name = TEST_NAME

    driver.get(Locators.PAGE_URL)
    driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()
    driver.find_element(*Locators.REGISTER_LINK).click()
    driver.find_element(*Locators.NAME_REG).send_keys(name)
    driver.find_element(*Locators.EMAIL_REG).send_keys(email)
    driver.find_element(*Locators.PASSWORD_REG).send_keys(short_password)
    driver.find_element(*Locators.BUTTON_REG).click()

    # Ждём появления ошибки
    error = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_ERROR))
    assert error.is_displayed()
    assert error.text == "Некорректный пароль"