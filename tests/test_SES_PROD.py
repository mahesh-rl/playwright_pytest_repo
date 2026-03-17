from pickle import load
import re
from playwright.sync_api import Page, expect
import pytest
from pages.SES_login_page import LoginPage
from pages.SES_home_page import Homepage
from config import SES_PROD_URL

def get_csv_data() -> list:
    import csv
    data = []
    with open("./test_data/my_data.csv", newline='') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            data.append(row)
    return data

def get_json_data() -> list:
    import json
    with open("./test_data/SES_data.json", "r") as jsonfile:
        data = json.load(jsonfile)
    return [(item["username"], item["password"]) for item in data]

# @pytest.mark.parametrize("username, password", get_csv_data())
@pytest.mark.parametrize("username, password", get_json_data())
def test_example(page: Page, username: str, password: str) -> None:
    login_page = LoginPage(page)
    homepage = Homepage(page)


    page.goto(SES_PROD_URL)
    login_page.no_thanks_button.click()
    login_page.sign_in_text.hover()
    expect(login_page.sign_in_text).to_contain_text("Sign In")
    login_page.sign_in_button.click(force=True)
    login_page.username_input.fill(username)
    login_page.submit_continue_button.click()
    login_page.password_input.fill(password)
    login_page.submit_button_to_login.click()
    expect(homepage.profile_menu_username).to_be_visible()
    homepage.profile_menu_username.hover()
    expect(homepage.profile_menu).to_contain_text("Hello, test")
    login_page.sign_out_button.click()
    login_page.sign_in_text.hover()
    expect(login_page.sign_in_text).to_contain_text("Sign In")
