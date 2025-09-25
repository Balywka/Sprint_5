import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators

class TestLogin:
    def test_login_from_main_page(self, driver, registered_user):
        email, password = registered_user
        driver.get(Locators.PAGE_URL)
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*Locators.INPUT_EMAIL_LOGIN).send_keys(email)
        driver.find_element(*Locators.INPUT_PASSWORD_LOGIN).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON_FORM).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Locators.PAGE_URL))
        assert driver.current_url == Locators.PAGE_URL

    def test_login_from_personal_account(self, driver, registered_user):
        email, password = registered_user
        driver.get(Locators.PAGE_URL)
        driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*Locators.INPUT_EMAIL_LOGIN).send_keys(email)
        driver.find_element(*Locators.INPUT_PASSWORD_LOGIN).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON_FORM).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Locators.PAGE_URL))
        assert driver.current_url == Locators.PAGE_URL

    def test_login_from_registration_form(self, driver, registered_user):
        email, password = registered_user
        driver.get(Locators.PAGE_URL)
        driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*Locators.REGISTER_LINK).click()
        driver.find_element(*Locators.LOGIN_LINK_ON_PAGES).click()
        driver.find_element(*Locators.INPUT_EMAIL_LOGIN).send_keys(email)
        driver.find_element(*Locators.INPUT_PASSWORD_LOGIN).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON_FORM).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Locators.PAGE_URL))
        assert driver.current_url == Locators.PAGE_URL

    def test_login_from_forgot_password_page(self, driver, registered_user):
        email, password = registered_user
        driver.get(Locators.PAGE_URL)
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*Locators.FORGOT_PASSWORD_LINK).click()
        driver.find_element(*Locators.LOGIN_LINK_ON_PAGES).click()  # ссылка "Войти" на странице восстановления
        driver.find_element(*Locators.INPUT_EMAIL_LOGIN).send_keys(email)
        driver.find_element(*Locators.INPUT_PASSWORD_LOGIN).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON_FORM).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Locators.PAGE_URL))
        assert driver.current_url == Locators.PAGE_URL