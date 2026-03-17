from pickle import load
import re
from playwright.sync_api import Page, expect
import pytest
from pages.orangehrm_login_page import LoginPage
from pages.orangehrm_home_page import Homepage
from config import BASE_URL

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
    with open("./test_data/data.json", "r") as jsonfile:
        data = json.load(jsonfile)
    return [(item["username"], item["password"]) for item in data]

# @pytest.mark.parametrize("username, password", get_csv_data())
@pytest.mark.parametrize("username, password", get_json_data())
def test_example(page: Page, username: str, password: str) -> None:
    login_page = LoginPage(page)
    homepage = Homepage(page)


    page.goto(BASE_URL)
    login_page.fill_username(username)
    login_page.fill_password(password)
    login_page.click_login()
    page.wait_for_load_state("networkidle")
    expect(homepage.dashboard_link).to_be_visible()
    expect(homepage.banner).to_contain_text("Upgrade")
    expect(homepage.admin_link).to_be_visible()
    expect(homepage.requirement).to_contain_text("Recruitment")
    expect(homepage.graphTexts).to_contain_text("Engineering")
    expect(homepage.graphTexts).to_contain_text("Human Resources")
    expect(homepage.graphTexts).to_contain_text("Unassigned")
