

class LoginPage:
    def __init__(self,page):
        self.page = page

    def login_with_user_and_password(self, user_text, password_text):
        print (f"login with user {user_text} and password {password_text}")
        user = self.page.locator("[name='user-name']")

        user.fill(user_text)
        password = self.page.locator("[id='password']")
        password.fill(password_text)

        login_button = self.page.get_by_text("Login")
        login_button.click()

