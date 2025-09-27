import random
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from data import TEST_NAME

def generate_email(): # рандом почты
    name = "Valenti"
    surname = "Osipova"
    cohort = "31"
    digits = ''.join(random.choices(string.digits, k=3))
    domain = "yandex.ru"
    return f"{name}{surname}{cohort}{digits}@{domain}"


    #Генерирует пароль длиной не менее 6 символов#
def generate_password(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))


    # функция для регистрации
def register_user(driver, email, password, name=TEST_NAME):
    driver.get(Locators.PAGE_URL)
    driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
    driver.find_element(*Locators.REGISTER_LINK).click()

    driver.find_element(*Locators.NAME_REG).send_keys(name)
    driver.find_element(*Locators.EMAIL_REG).send_keys(email)
    driver.find_element(*Locators.PASSWORD_REG).send_keys(password)
    driver.find_element(*Locators.BUTTON_REG).click()

    # Ждём редирект на страницу входа
    WebDriverWait(driver, 5).until(EC.url_to_be(Locators.LOGIN_URL))
    return email, password