from playwright.sync_api import Page

def test_1(page: Page):
    print("iefugnr")

    page.goto(
        "https://himanshu.com"
    )

def test_2(page:Page):
    print("I'm test2")
    page.goto("https://retemyprof.dev")