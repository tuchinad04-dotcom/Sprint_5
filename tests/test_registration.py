
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import NAME_INPUT, EMAIL_INPUT, PASSWORD_INPUT
from helpers import generate_email, generate_password

BASE_URL = "https://stellarburgers.education-services.ru/"


def test_successful_registration(driver):
    driver.get(BASE_URL + "register")

    wait = WebDriverWait(driver, 15)

    name = wait.until(
        EC.visibility_of_element_located(NAME_INPUT)
    )
    email = driver.find_element(*EMAIL_INPUT)
    password = driver.find_element(*PASSWORD_INPUT)

    name.send_keys("Тест Тестов")
    email.send_keys(generate_email())
    password.send_keys(generate_password())

    driver.find_element(
        By.XPATH, "//button[contains(text(), 'Зарегистрироваться')]"
    ).click()

    wait.until(EC.url_contains("/login"))

    assert "/login" in driver.current_url


def test_registration_with_short_password_shows_error(driver):
    driver.get(BASE_URL + "register")

    driver.find_element(*NAME_INPUT).send_keys("Тест Тестов")
    driver.find_element(*EMAIL_INPUT).send_keys(generate_email())
    driver.find_element(*PASSWORD_INPUT).send_keys("123")

    driver.find_element(
        By.XPATH, "//button[contains(text(), 'Зарегистрироваться')]"
    ).click()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(), 'Некорректный пароль')]")
        )
    )

    assert error.is_displayed()
