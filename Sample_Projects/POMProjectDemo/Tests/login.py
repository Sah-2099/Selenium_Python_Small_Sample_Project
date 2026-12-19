import sys
import time
import unittest
from selenium import webdriver
import HtmlTestRunner
from selenium.webdriver.common.by import By


ROOT_DIR = r"C:\Users\asah6\PycharmProjects\Selenium"
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from Sample_Projects.POMProjectDemo.Pages.loginPage import LoginPage
from Sample_Projects.POMProjectDemo.Pages.homePage import HomePage


class LoginTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(10)
        cls.driver.maximize_window()

    def test_01_login_valid(self):
        driver = self.driver
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

        login = LoginPage(driver)
        login.enter_username("Admin")
        login.enter_password("admin123")
        login.click_login()

        self.assertIn("dashboard", driver.current_url.lower())

        homepage = HomePage(driver)
        homepage.click_logo()
        homepage.click_logout()

        time.sleep(2)

    def test_02_login_invalid_username(self):
        driver = self.driver
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

        login = LoginPage(driver)
        login.enter_username("Admin1")
        login.enter_password("admin123")
        login.click_login()
        message = driver.find_element(By.CLASS_NAME, "").text
        self.assertEqual(message, "Invalid credentials123")

        time.sleep(2)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        print("Test Completed")


if __name__ == "__main__":
    unittest.main(
        testRunner=HtmlTestRunner.HTMLTestRunner(
            output=r"C:\Users\asah6\PycharmProjects\Selenium\Reports",
            combine_reports=True,
        )
    )