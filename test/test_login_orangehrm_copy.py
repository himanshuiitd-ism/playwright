import re
from playwright.sync_api import Page, expect
from pages.orangehrm_login_page import LoginPage
from pages.orangehrm_home_page import HomePage

def test_example(page: Page) -> None:
    login = LoginPage(page)
    home = HomePage(page)

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    login.enter_username("Admin")
    login.enter_password("admin123")
    login.click_login()

    home.show_div()
    home.click_admin()
    home.click_recruitement()
    
    

# from playwright.sync_api import sync_playwright, expect

# URL = "https://tripii-trip-psi.vercel.app/auth"

# USERNAME = "himanshu"
# PASSWORD = "admin@himanshu"

# TOTAL_LOGINS = 100

# with sync_playwright() as p:

#     browser = p.chromium.launch(
#         headless=False
#     )

#     for i in range(TOTAL_LOGINS):

#         page = browser.new_page()

#         try:
#             page.goto(URL)

#             # Username
#             page.get_by_role(
#                 "textbox",
#                 name="your username or email"
#             ).fill(USERNAME)

#             # Password
#             page.get_by_role(
#                 "textbox",
#                 name="••••••••"
#             ).fill(PASSWORD)

#             # Login
#             page.locator("form").get_by_role(
#                 "button",
#                 name="Sign In"
#             ).click()

#             # Wait for navigation
#             page.wait_for_load_state("networkidle")

#             # Verify login
#             current_url = page.url

#             if "/auth" not in current_url:
#                 print(f"✅ Login {i+1} SUCCESS")
#                 print(f"   URL: {current_url}")
#             else:
#                 print(f"❌ Login {i+1} FAILED")
#                 print(f"   Still on auth page")

#             page.close()

#         except Exception as e:
#             print(f"❌ Login {i+1} ERROR")
#             print(e)

#             page.close()

#     browser.close()