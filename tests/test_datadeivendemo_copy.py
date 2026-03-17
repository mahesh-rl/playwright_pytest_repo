import re
from playwright.sync_api import Page, expect
import pytest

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
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role("link", name="Dashboard")).to_be_visible()
    expect(page.get_by_role("banner")).to_contain_text("Upgrade")
    expect(page.get_by_role("link", name="Admin")).to_be_visible()
    expect(page.get_by_label("Sidepanel").get_by_role("list")).to_contain_text("Recruitment")
    expect(page.locator("#app")).to_contain_text("Engineering")
    expect(page.locator("#app")).to_contain_text("Human Resources")
    expect(page.locator("#app")).to_contain_text("Unassigned")

