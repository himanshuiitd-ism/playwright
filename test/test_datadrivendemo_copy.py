import re
from playwright.sync_api import Page, expect
import pytest

def get_csv_data() -> list:
    import csv
    data = []
    with open("data.csv",newline='') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            data.append(row)
    return data

def get_json_data() -> list:
    import json
    with open("data.json", "r") as file:
        data = json.load(file)
    return [(item['username'],item['password']) for item in data]

@pytest.mark.parametrize(
  "username,password",
  get_json_data()
)

def test_example(page: Page, username, password) -> None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(
    re.compile("dashboard"),
    timeout=5000
    )
    page.locator("div").filter(has_text="Time at WorkPunched").nth(3).click()
    page.get_by_role("link", name="Admin").click()
    page.get_by_role("link", name="Recruitment").click()





    