import os
from appium import webdriver
from Utills.desired_cap import CapabilitiesBuilder
from Utills.appium_server import AppiumServerManager


class DriverFactory:
    _worker_drivers = {}
    _worker_services = {}

    @staticmethod
    def _get_worker_id():
        return os.environ.get("PYTEST_XDIST_WORKER", "master")

    @staticmethod
    def init_driver(platform, udid):
        worker_id = DriverFactory._get_worker_id()

        # Start the server and track the service object directly on this worker
        url, service = AppiumServerManager.start()
        DriverFactory._worker_services[worker_id] = service

        if platform == "android":
            options = CapabilitiesBuilder.android(udid)
        elif platform == "ios":
            options = CapabilitiesBuilder.ios(udid)
        else:
            raise ValueError(f"Unsupported platform: {platform}")

        driver = webdriver.Remote(url, options=options)
        DriverFactory._worker_drivers[worker_id] = driver
        return driver

    @staticmethod
    def quit_driver():
        worker_id = DriverFactory._get_worker_id()

        # 1. Quit the mobile driver session for this worker
        driver = DriverFactory._worker_drivers.get(worker_id)
        if driver:
            try:
                driver.quit()
            except Exception:
                pass
            DriverFactory._worker_drivers[worker_id] = None

        # 2. Stop the Appium server object for this worker
        service = DriverFactory._worker_services.get(worker_id)
        if service and service.is_running:
            try:
                service.stop()
            except Exception:
                pass
            DriverFactory._worker_services[worker_id] = None
