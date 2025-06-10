# home.py

from selenium import webdriver
from selenium.webdriver.common.by import By
from guara.transaction import AbstractTransaction
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class OpenApp(AbstractTransaction):
    def do(
        self, url: str,
    ) -> str:
        self._driver.get(url)
        return self._driver.title

    def undo(self):
        return super().undo()

class FillForm(AbstractTransaction):
    def __init__(self, driver):
        super().__init__(driver)
        self._driver : webdriver.Chrome

    def do(self, with_text, with_password):
        self._fill_input(with_text)
        self._fill_password(with_password)
        self._submit()
        return self._get_confirmation()

    def _get_confirmation(self):
        message = WebDriverWait(self._driver, 20).until(
            EC.presence_of_element_located((By.ID, "message"))).text
        return message

    def _submit(self):
        submit_button = self._driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        submit_button.click()

    def _fill_password(self, with_password):
        password_input = self._driver.find_element(By.NAME, "my-password")
        password_input.send_keys(with_password)

    def _fill_input(self, with_text):
        text_input = self._driver.find_element(By.ID, "my-text-id")
        text_input.send_keys(with_text)
