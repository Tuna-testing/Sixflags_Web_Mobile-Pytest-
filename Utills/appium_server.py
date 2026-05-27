import socket
from appium.webdriver.appium_service import AppiumService

def get_free_port():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("", 0))
    port = s.getsockname()[1]
    s.close()
    return port

class AppiumServerManager:
    @staticmethod
    def start(port=None):
        if port is None:
            port = get_free_port()
        service = AppiumService()
        service.start(
            args=["--address", "127.0.0.1", "--port", str(port), "--base-path", "/"]
        )
        url = f"http://127.0.0.1:{port}"
        # Return both the URL and the actual running service object directly
        return url, service
