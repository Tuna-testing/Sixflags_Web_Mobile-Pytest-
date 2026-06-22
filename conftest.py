'''import pytest
from Utills.driver_manager import DriverFactory

@pytest.fixture(scope="function")
def driver(request):
    if request.node.get_closest_marker("android"):
        platform = "android"
        udid = "f8c1ced"   # your Android device UDID
    elif request.node.get_closest_marker("ios"):
        platform = "ios"
        udid = "00008110-000854660121401E"   # your iOS device UDID
    else:
        raise ValueError(f"Test {request.node.name} must be marked with @pytest.mark.android or @pytest.mark.ios")

    driver = DriverFactory.init_driver(platform, udid)
    yield driver
    DriverFactory.quit_driver()'''






import pytest
from Utills.driver_manager import DriverFactory
from Utills.property_reader import PropertyReader

@pytest.fixture(scope="function")
def platform(request):
    if request.node.get_closest_marker("android"):
        return "android"
    elif request.node.get_closest_marker("ios"):
        return "ios"
    else:
        raise ValueError("Test must be marked with @pytest.mark.android or @pytest.mark.ios")

@pytest.fixture(scope="function")
def driver(platform):
    # Map UDID per platform
    if platform == "android":
        udid = PropertyReader.get_prop("androidUDID")   # Android UDID
    elif platform == "ios":
        udid = PropertyReader.get_prop("iphoneUDID")   # iOS UDID

    driver = DriverFactory.init_driver(platform, udid)
    yield driver
    DriverFactory.quit_driver()



