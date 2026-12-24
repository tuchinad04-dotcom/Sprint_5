
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from helpers import get_test_credentials
from locators import (
    BUNS_TAB,
    SAUCES_TAB,
    FILLINGS_TAB,
    CURRENT_TAB,
    EMAIL_INPUT,
    PASSWORD_INPUT,
    LOGIN_BUTTON,
    PERSONAL_ACCOUNT_LINK,
    CONSTRUCTOR_LINK,
    LOGO,
)

BASE_URL = "https://stellarburgers.education-services.ru/"


def wait_for_active_tab(driver, expected_text):
    wait = WebDriverWait(driver, 10)
    wait.until(
        lambda d: d.find_element(*CURRENT_TAB).text.strip() == expected_text
    )


class TestConstructor:

    def test_constructor_sections_switch(self, driver):
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 15)

        wait.until(EC.element_to_be_clickable(SAUCES_TAB)).click()
        wait_for_active_tab(driver, "Соусы")

        wait.until(EC.element_to_be_clickable(FILLINGS_TAB)).click()
        wait_for_active_tab(driver, "Начинки")

        wait.until(EC.element_to_be_clickable(BUNS_TAB)).click()
        wait_for_active_tab(driver, "Булки")

    def test_constructor_link_and_logo_from_account_area(self, driver):
        driver