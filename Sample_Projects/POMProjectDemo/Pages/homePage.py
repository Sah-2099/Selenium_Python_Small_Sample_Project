from selenium.webdriver.common.by import By


class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.user_dropdown_locator = (By.CLASS_NAME, "oxd-userdropdown-name")
        self.logout_link_locator = (By.LINK_TEXT, "Logout")

    def click_logo(self):
        self.driver.find_element(*self.user_dropdown_locator).click()

    def click_logout(self):
        self.driver.find_element(*self.logout_link_locator).click()