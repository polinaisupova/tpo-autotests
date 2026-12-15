"""Базовый класс Page Object: общие действия со страницей."""
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class BasePage:
    def __init__(self, driver: WebDriver, url: str, timeout: int = 5):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.url)
        return self

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        if text:
            element.send_keys(text)

    def select_by_value(self, locator, value):
        Select(self.find(locator)).select_by_value(value)

    def text_of(self, locator):
        return self.find(locator).text

    def is_visible(self, locator):
        return self.find(locator).is_displayed()

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def screenshot(self, path):
        self.driver.save_screenshot(str(path))
