from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import BUNS_TAB, SAUCES_TAB, FILLINGS_TAB, CURRENT_TAB

BASE_URL = "https://stellarburgers.education-services.ru/"


def wait_for_active_tab(driver, expected_text):
    wait = WebDriverWait(driver, 10)
    wait.until(
        lambda d: d.find_element(*CURRENT_TAB).text.strip() == expected_text
    )


def test_constructor_sections_switch(driver):
    driver.get(BASE_URL)
    wait = WebDriverWait(driver, 15)

    wait.until(EC.element_to_be_clickable(SAUCES_TAB)).click()
    wait_for_active_tab(driver, "Соусы")

    wait.until(EC.element_to_be_clickable(FILLINGS_TAB)).click()
    wait_for_active_tab(driver, "Начинки")

    wait.until(EC.element_to_be_clickable(BUNS_TAB)).click()
    wait_for_active_tab(driver, "Булки")


def test_constructor_link_and_logo_from_account_area(driver):
    # Проверка переходов из личного кабинета выполняется после авторизации.
    import os
    from helpers import get_test_credentials
    from locators import EMAIL_INPUT, PASSWORD_INPUT, LOGIN_BUTTON, PERSONAL_ACCOUNT_LINK, CONSTRUCTOR_LINK, LOGO

    driver.get(BASE_URL + "login")
    email, password = get_test_credentials()
    wait = WebDriverWait(driver, 15)
    wait.until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(email)
    driver.find_element(*PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LOGIN_BUTTON).click()
    wait.until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_LINK)).click()
    wait.until(EC.url_contains("account"))

    wait.until(EC.element_to_be_clickable(CONSTRUCTOR_LINK)).click()
    wait.until(EC.url_to_be(BASE_URL))
    driver.find_element(*PERSONAL_ACCOUNT_LINK).click()
    wait.until(EC.url_contains("account"))
    wait.until(EC.element_to_be_clickable(LOGO)).click()
    wait.until(EC.url_to_be(BASE_URL))
    assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")
