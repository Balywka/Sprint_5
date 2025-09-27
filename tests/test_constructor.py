import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from data import CONSTRUCTOR_SECTIONS

class TestConstructorPage:
    @pytest.mark.parametrize("section_name, section_locator", CONSTRUCTOR_SECTIONS)
    def test_switch_to_section(self, driver, section_name, section_locator):
        driver.get(Locators.PAGE_URL)
        # Ждём, пока вкладка станет кликабельной
        WebDriverWait(driver, 10).until(lambda d: d.find_element("xpath", section_locator).is_displayed())
        element = driver.find_element("xpath", section_locator)
        driver.execute_script("arguments[0].click();", element)

        # Проверка активности
        WebDriverWait(driver, 5).until(lambda d: "tab_tab_type_current" in d.find_element("xpath", section_locator).get_attribute("class"))