from playwright.sync_api import Page, expect

class HomePage:
  def __init__(self, page: Page):
    self.page = page

    self.get_div = page.locator("div").filter(has_text="Time at WorkPunched").nth(3)
    
    self.admin_link = page.get_by_role("link", name="Admin")

    self.recruitement_link = page.get_by_role("link", name="Recruitment")

  def show_div(self):
    self.get_div.click()

  def click_admin(self):
    self.admin_link.click()

  def click_recruitement(self):
    self.recruitement_link.click()