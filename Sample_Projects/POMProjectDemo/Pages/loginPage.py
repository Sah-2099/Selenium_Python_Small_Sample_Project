from selenium.webdriver.common.by import By

from Sample_Projects.POMProjectDemo.Locators.locators import Locators


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_locator = Locators.username_locator
        self.password_locator = (By.NAME, "password")
        self.submit_locator = (By.CSS_SELECTOR, "button[type='submit']")
        self.invalid_username_message = (
            By.CSS_SELECTOR,
            ".oxd-alert-content.oxd-alert-content--error",
        )

    def enter_username(self, username):
        field = self.driver.find_element(*self.username_locator)
        field.clear()
        field.send_keys(username)

    def enter_password(self, password):
        field = self.driver.find_element(*self.password_locator)
        field.clear()
        field.send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.submit_locator).click()

    def check_invalid_username_message(self):
        return self.driver.find_element(*self.invalid_username_message).text