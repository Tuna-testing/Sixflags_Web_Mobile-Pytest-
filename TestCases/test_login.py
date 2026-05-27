import pytest
from page.login_page import LoginPage

@pytest.mark.android
def test_app_launch_android(driver):
    home = LoginPage(driver, "android")
    assert home.welcome_message().is_displayed()
    print("✅ Android app launched and Welcome message visible")

@pytest.mark.ios
def test_app_launch_ios(driver):
    home = LoginPage(driver, "ios")
    assert home.welcome_message().is_displayed()
    print("✅ iOS app launched and Welcome message visible")
