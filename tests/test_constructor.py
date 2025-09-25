import time
import pytest
from locators import Locators


class TestConstructorPage:

    def test_constructor_transfer_sauce(self, driver):
        driver.get(Locators.PAGE_URL)
        driver.find_element(*Locators.SAUCES_LINK).click()
        time.sleep(0.3)  # даём React обновить DOM
        assert "tab_tab_type_current" in driver.find_element(*Locators.SAUCES_LINK).get_attribute("class")

    def test_constructor_transfer_filling(self, driver):
        driver.get(Locators.PAGE_URL)
        driver.find_element(*Locators.FILLINGS_LINK).click()
        time.sleep(1)
        assert "tab_tab_type_current" in driver.find_element(*Locators.FILLINGS_LINK).get_attribute("class")

    def test_constructor_transfer_bread(self, driver):
        driver.get(Locators.PAGE_URL)
        # Уходим с "Булок"
        driver.find_element(*Locators.FILLINGS_LINK).click()
        time.sleep(1)
        # Возвращаемся на "Булки"
        driver.find_element(*Locators.BUNS_LINK).click()
        time.sleep(1)
        assert "tab_tab_type_current" in driver.find_element(*Locators.BUNS_LINK).get_attribute("class")