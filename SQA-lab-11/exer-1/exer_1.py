
from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    # Open Wikipedia
    driver.get("https://www.wikipedia.org")

    # Maximize browser
    driver.maximize_window()

    # Wait for page to load
    time.sleep(2)

    # Save browser screenshot
    driver.save_screenshot("wikipedia_screenshot.png")

    print("Screenshot saved successfully.")

    # Capture screenshot as Base64
    screenshot_b64 = driver.get_screenshot_as_base64()
    print("Base64 characters:", len(screenshot_b64))

    # Capture screenshot as PNG bytes
    screenshot_bytes = driver.get_screenshot_as_png()
    print("PNG bytes:", len(screenshot_bytes))

finally:
    driver.quit()
