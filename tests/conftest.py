import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    """Поднимает Chrome для теста и гарантированно закрывает браузер."""
    options = Options()
    options.add_argument("--window-size=1440,1000")
    # Для запуска в CI можно включить headless: HEADLESS=1
    import os
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
