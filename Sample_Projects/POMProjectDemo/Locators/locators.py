from selenium.webdriver.common.by import By

class Locators:

    # login page objects
    username_locator = (By.NAME, "username")
    password_locator = (By.NAME, "password")
    submit_locator = (By.CSS_SELECTOR, "button[type='submit']")


    # home page objects
    user_dropdown_locator = (By.CLASS_NAME, "oxd-userdropdown-name")
    logout_link_locator = (By.LINK_TEXT, "Logout")