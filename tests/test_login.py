import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from helpers import get_test_credentials
from locators import (
    LOGIN_TO_ACCOUNT_BUTTON, PERSONAL_ACCOUNT_LINK, REGISTER_LINK,
    FORGOT_PASSWORD_LINK, LOGIN_LINK, EMAIL_INPUT, PASSWORD_INPUT,
    LOGIN_BUTTON, CONSTRUCTOR_LINK
)

BASE_URL = "https://stellarburgers.education-services.ru/"


def perform_login(driver):
    email, password = get_test_credentials()
    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.visibility_of_element_located(EMAIL_INPUT)
    ).send_keys(email)

    driver.find_element(*PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LOGIN_BUTTON).click()

    wait.until(EC.url_to_be(BASE_URL))


@pytest.mark.parametrize("entry_point", ["main", "account", "registration", "recovery"])
def test_login_from_all_entry_points(driver, entry_point):
    driver.get(BASE_URL)
    wait = WebDriverWait(driver, 15)

    if entry_point == "main":
        wait.until(EC.element_to_be_clickable(LOGIN_TO_ACCOUNT_BUTTON)).click()
    elif entry_point == "account":
        wait.until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_LINK)).click()
    elif entry_point == "registration":
        driver.get(BASE_URL + "register")
        wait.until(EC.element_to_be_clickable(LOGIN_LINK)).click()
    else:
        driver.get(BASE_URL + "forgot-password")
        wait.until(EC.element_to_be_clickable(LOGIN_LINK)).click()

    perform_login(driver)
    assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")
