from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from helpers import get_test_credentials
from locators import (
    PERSONAL_ACCOUNT_LINK, EMAIL_INPUT, PASSWORD_INPUT, LOGIN_BUTTON,
    PROFILE_HEADING, LOGOUT_BUTTON, LOGIN_HEADING
)

BASE_URL = "https://stellarburgers.education-services.ru/"


def login(driver):
    email, password = get_test_credentials()
    wait = WebDriverWait(driver, 15)
    wait.until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(email)
    driver.find_element(*PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LOGIN_BUTTON).click()
    wait.until(EC.url_to_be(BASE_URL))


def test_open_personal_account(driver):
    driver.get(BASE_URL + "login")
    login(driver)
    wait = WebDriverWait(driver, 15)
    wait.until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_LINK)).click()
    wait.until(EC.url_contains("account"))
    assert "account" in driver.current_url


def test_logout_from_personal_account(driver):
    driver.get(BASE_URL + "login")
    login(driver)
    wait = WebDriverWait(driver, 15)
    driver.find_element(*PERSONAL_ACCOUNT_LINK).click()
    wait.until(EC.url_contains("account"))
    wait.until(EC.element_to_be_clickable(LOGOUT_BUTTON)).click()
    wait.until(EC.visibility_of_element_located(LOGIN_HEADING))
    assert "login" in driver.current_url
