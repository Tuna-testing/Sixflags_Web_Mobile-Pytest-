class LoginAction:
    def __init__(self, login_page):
        self.page = login_page

    def login(self, email, password):
        self.page.enter_email().send_keys(email)
        self.page.enter_password().send_keys(password)
        self.page.submit_button().click()
