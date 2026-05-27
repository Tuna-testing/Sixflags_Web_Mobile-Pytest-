import os
import time

def take_screenshot(driver, name="failure"):
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    path = f"screenshots/{name}_{timestamp}.png"
    os.makedirs("screenshots", exist_ok=True)
    driver.save_screenshot(path)
    return path
