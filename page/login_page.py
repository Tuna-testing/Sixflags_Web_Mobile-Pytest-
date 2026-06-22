from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.remote.webelement import WebElement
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


#Enter email screen - accessibilityId
title_accessibilityId = "auto_LoginTitle"
description_accessibilityId = "auto_LoginDescription"
emailPlaceHolder_classNme = "auto_EmailInputField"
emailTextBox_classNme = "XCUIElementTypeTextField"
submitButton_accessibilityId = "auto_ContinueButton"
continueAsGuest_accessibilityId = "auto_ContinueAsGuestButton"
emailError_xpath = "//XCUIElementTypeStaticText[@name=\"auto_EmailInputField\" and @label=\"Invalid email address.\"]"

#Signup bottom sheet
emaiNotFound_accessibilityId = "auto_LoginDescription"
signupDescription_xpath = "//XCUIElementTypeStaticText[@label=\"Email Not Found\"]/following-sibling::XCUIElementTypeStaticText[1]"
signUpButton_accessibilityId = "Sign Up"

#signup form
signupFormTitle_accessibilityId = "Create An Account"
signupDescription_accessibilityId = "Welcome To Six Flags!"
firstNamePlaceHolder_accessibilityId = "First Name*"
firstNameTextBox_xpath = "//XCUIElementTypeStaticText[@name=\"First Name*\"]/following-sibling::XCUIElementTypeTextField[1]"
lastNamePlaceHolder_accessibilityId = "Last Name*"
lastNameTextBox_xpath = "//XCUIElementTypeStaticText[@name=\"Last Name*\"]/following-sibling::XCUIElementTypeTextField[1]"
DOB_placeHolder_accessibilityId = "*Date of Birth*"
calendar_placeHolder_accessibilityId = "Images/calender"
month_xpath = "//XCUIElementTypePickerWheel[3]"

clossButton_accessibilityId = "Images/crossButton"