"""Page Object для страницы «Форма обратной связи»."""
from selenium.webdriver.common.by import By

from .base_page import BasePage


class ContactPage(BasePage):
    NAME = (By.ID, "name")
    EMAIL = (By.ID, "email")
    PHONE = (By.ID, "phone")
    TOPIC = (By.ID, "topic")
    MESSAGE = (By.ID, "message")
    CONSENT = (By.ID, "consent")
    SUBMIT = (By.ID, "submit")
    SUCCESS = (By.ID, "success-message")

    @staticmethod
    def error_locator(field):
        return (By.ID, f"{field}-error")

    def fill_form(self, name="", email="", phone="", topic="", message="", consent=False):
        self.type(self.NAME, name)
        self.type(self.EMAIL, email)
        self.type(self.PHONE, phone)
        if topic:
            self.select_by_value(self.TOPIC, topic)
        self.type(self.MESSAGE, message)
        checkbox = self.find(self.CONSENT)
        if checkbox.is_selected() != consent:
            checkbox.click()
        return self

    def submit(self):
        self.click(self.SUBMIT)
        return self

    def success_text(self):
        return self.wait_visible(self.SUCCESS).text

    def is_success_shown(self):
        return self.find(self.SUCCESS).is_displayed()

    def error_text(self, field):
        return self.text_of(self.error_locator(field))
