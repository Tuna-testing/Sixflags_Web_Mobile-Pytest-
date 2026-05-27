import os
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions


class CapabilitiesBuilder:

    @staticmethod
    def _get_unique_ports():
        """Helper to dynamically calculate unique ports based on the parallel worker thread."""
        worker_id = os.environ.get("PYTEST_XDIST_WORKER", "master")
        # Extract the number from 'gw0', 'gw1' etc. Default to 0 for single-threaded.
        worker_num = int(worker_id.replace("gw", "")) if "gw" in worker_id else 0

        # Calculate distinct ports so workers never collide
        system_port = 8200 + worker_num
        wda_port = 8100 + worker_num
        return system_port, wda_port

    @staticmethod
    def android(udid):
        options = UiAutomator2Options()
        options.set_capability("platformName", "Android")
        options.set_capability("platformVersion", "14")
        options.set_capability("automationName", "UiAutomator2")
        options.set_capability("udid", udid)

        options.set_capability("appium:appPackage", "com.sixflags.android")
        options.set_capability("appium:appActivity", "com.sixflags.android.MainActivity")
        options.set_capability("appium:appWaitActivity", "com.sixflags.android.MainActivity")

        options.set_capability("appium:appWaitDuration", 15000)
        options.set_capability("appium:newCommandTimeout", 600)
        options.set_capability("appium:uiautomator2ServerLaunchTimeout", 360000)
        options.set_capability("appium:uiautomator2ServerInstallTimeout", 60000)

        options.set_capability("appium:autoGrantPermissions", True)
        options.set_capability("appium:ignoreHiddenApiPolicyError", True)  # ✅ lowercase
        options.set_capability("appium:noReset", True)
        options.set_capability("appium:fullReset", False)
        options.set_capability("appium:forceAppLaunch", True)

        return options

    @staticmethod
    def ios(udid):
        _, wda_local_port = CapabilitiesBuilder._get_unique_ports()
        options = XCUITestOptions()

        options.set_capability("platformName", "iOS")
        options.set_capability("platformVersion", "18.7.8")
        options.set_capability("automationName", "XCUITest")
        options.set_capability("deviceName", "iPhone 14")
        options.set_capability("udid", udid)
        options.set_capability("bundleId", "com.sixflags.ios")

        # Assign a unique local port for the WebDriverAgent runner
        options.set_capability("appium:wdaLocalPort", wda_local_port)

        options.set_capability("showXcodeLog", True)
        options.set_capability("clearSystemFiles", True)
        options.set_capability("wdaStartupRetries", 2)
        options.set_capability("wdaStartupRetryInterval", 3)
        options.set_capability("xcodeOrgId", "24295WXK2R")
        options.set_capability("xcodeSigningId", "iPhone Developer")
        options.set_capability("autoAcceptAlerts", True)
        options.set_capability("sendKeyStrategy", "setValue")
        options.set_capability("usePrebuiltWDA", True)
        options.set_capability("shouldUseSingletonTestManager", True)

        # ✅ FIX: Changed 'Appium:' prefix to lowercase 'appium:' to conform to Appium W3C specifications
        options.set_capability("appium:maxTypingFrequency", 3)
        options.set_capability("waitForIdleTimeout", 0)
        options.set_capability("ignoreHiddenApiPolicyError", True)
        return options
