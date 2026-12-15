import pathlib
import sys

import pytest
from selenium import webdriver

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from pages.contact_page import ContactPage  # noqa: E402

CONTACT_URL = (ROOT / "app" / "contact.html").as_uri()
SHOTS = ROOT / "screenshots"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=700,1000")
    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()


@pytest.fixture
def contact_page(driver):
    SHOTS.mkdir(exist_ok=True)
    return ContactPage(driver, CONTACT_URL).open()
