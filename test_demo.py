import pytest
import home
from selenium import webdriver
from guara.transaction import Application
from guara import it

@pytest.fixture
def google():
    google = Application(webdriver.Chrome())
    google.at(
        home.OpenApp,
        url="https://www.selenium.dev/selenium/web/web-form.html"
    )
    yield google
    google.undo()


def test_google_search(google: Application):
    google.at(
        home.FillForm, with_text="guara", with_password="123"
    ).asserts(it.IsEqualTo, "Received!")