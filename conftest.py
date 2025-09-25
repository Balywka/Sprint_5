import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from helpers import register_user, generate_email, generate_password


@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.fixture
def test_email():
    return generate_email()

@pytest.fixture
def test_password():
    return generate_password()


@pytest.fixture
def registered_user(driver, test_email, test_password):
    register_user(driver, test_email, test_password)
    return test_email, test_password


@pytest.fixture
def authorized_user(driver, registered_user):
    email, password = registered_user
    driver.find_element(*Locators.INPUT_EMAIL_LOGIN).send_keys(email)
    driver.find_element(*Locators.INPUT_PASSWORD_LOGIN).send_keys(password)
    driver.find_element(*Locators.LOGIN_BUTTON_FORM).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(Locators.PAGE_URL))

    return email, password