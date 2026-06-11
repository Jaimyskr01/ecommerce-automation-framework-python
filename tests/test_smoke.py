
import sys
from pathlib import Path

# add project root to sys.path so "utils" can be imported when running tests
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils.driver_factory import get_driver

def test_homepage_title():
    driver = get_driver()

    driver.get("https://www.saucedemo.com")

    assert driver.title == "Swag Labs"

    driver.quit()