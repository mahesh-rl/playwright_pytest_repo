from playwright.sync_api import Page, expect


class Homepage:
    def __init__(self, page):
        self.page = page
        self.profile_menu_username = self.page.get_by_text("tp", exact=True)
        self.profile_menu = self.page.locator("#profile-menu")

        self.dashboard_link = self.page.get_by_role("link", name="Dashboard")
        self.banner = self.page.get_by_role("banner")
        self.admin_link = self.page.get_by_role("link", name="Admin")
        self.requirement = self.page.get_by_label("Sidepanel").get_by_role("list")
        self.graphTexts = self.page.locator("#app")

    def verify_dashboard_link_visible(self):
        expect(self.dashboard_link).to_be_visible()