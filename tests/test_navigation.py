import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helpers import register_user, generate_email, generate_password

class TestNavigation:

    def test_go_to_personal_account(self, driver):
        email = generate_email()
        password = generate_password()
        register_user(driver, email, password)

        driver.find_element(*Locators.INPUT_EMAIL_LOGIN).send_keys(email)
        driver.find_element(*Locators.INPUT_PASSWORD_LOGIN).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON_FORM).click()
        WebDriverWait(driver, 5).until(EC.url_to_be(Locators.PAGE_URL))

        driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.url_contains("/account"))
        assert "/account" in driver.current_url

    def test_go_to_constructor_from_account(self, driver):
        email = generate_email()
        password = generate_password()
        register_user(driver, email, password)

        driver.get(Locators.PAGE_URL + "account")
        driver.find_element(*Locators.CONSTRUCTOR_LINK).click()
        WebDriverWait(driver, 5).until(EC.url_to_be(Locators.PAGE_URL))
        assert driver.current_url == Locators.PAGE_URL

    def test_go_to_main_via_logo(self, driver):
        email = generate_email()
        password = generate_password()
        register_user(driver, email, password)

        driver.get(Locators.PAGE_URL + "account")
        driver.find_element(*Locators.LOGO_LINK).click()
        WebDriverWait(driver, 5).until(EC.url_to_be(Locators.PAGE_URL))
        assert driver.current_url == Locators.PAGE_URL

    def test_logout_from_account(self, driver):
        email = generate_email()
        password = generate_password()
        register_user(driver, email, password)

        driver.find_element(*Locators.INPUT_EMAIL_LOGIN).send_keys(email)
        driver.find_element(*Locators.INPUT_PASSWORD_LOGIN).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON_FORM).click()

        WebDriverWait(driver, 5).until(EC.url_to_be(Locators.PAGE_URL))

        driver.get(Locators.PAGE_URL + "account")
        driver.find_element(*Locators.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.url_to_be(Locators.LOGIN_URL))
        # На странице /login есть поле email — проверим его
        email_field = driver.find_element(*Locators.INPUT_EMAIL_LOGIN)
        assert email_field.is_displayed()