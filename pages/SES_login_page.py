from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.no_thanks_button = self.page.get_by_role("button", name="No Thanks")
        self.sign_in_text = self.page.get_by_role("button", name="Sign In / Register")
        self.sign_in_button = self.page.get_by_text("Sign In", exact=True).first

        frame = self.page.frame_locator("iframe[title=\"myschl-modal-iframe\"]")
        self.username_input = frame.get_by_role("textbox", name="enter email")
        self.submit_continue_button = frame.get_by_role("button", name="submit button to continue")
        self.password_input = frame.get_by_role("textbox", name="enter password")
        self.submit_button_to_login = frame.get_by_role("button", name="submit button to sign in")
        self.sign_out_button = self.page.get_by_role("button", name="Sign Out")

 