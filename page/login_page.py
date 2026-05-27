from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver, platform):
        self.driver = driver
        self.platform = platform.lower()

    def welcome_message(self):
        locators = {
            "android": (AppiumBy.XPATH, "//android.widget.TextView[@text='WELCOME']"),
            "ios": (AppiumBy.XPATH, "//XCUIElementTypeStaticText[@name='WELCOME']")
        }
        by, value = locators[self.platform]
        return WebDriverWait(self.driver, 30).until(
            EC.presence_of_element_located((by, value))
        )
