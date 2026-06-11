
import sys
from pathlib import Path

# add project root to sys.path so "utils" can be imported when running tests
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils.driver_factory import get_driver
from pages.login_page import LoginPage


def test_valid_login():
    driver = get_driver()
    login = LoginPage(driver)

    login.open()
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    assert "inventory" in driver.current_url

    driver.quit()


def test_invalid_login():
    driver = get_driver()
    login = LoginPage(driver)

    login.open()
    login.enter_username("wrong_user")
    login.enter_password("wrong_pass")
    login.click_login()

    error = login.get_error_message()

    assert "Epic sadface" in error

    driver.quit()