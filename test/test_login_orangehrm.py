import re
from playwright.sync_api import Page, expect
# from pages.orangehrm_login_page import LoginPage
# from pages.orangehrm_home_page import HomePage

def test_example(page: Page) -> None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    page.locator("div").filter(has_text="Time at WorkPunched").nth(3).click()
    page.get_by_role("link", name="Admin").click()
    page.get_by_role("link", name="Recruitment").click()
    