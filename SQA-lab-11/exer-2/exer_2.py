
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    # Open Google
    driver.get("https://www.google.com")

    # Locate Google logo
    logo = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "hplogo"))
    )

    # Capture only the logo
    logo.screenshot("google_logo.png")

    print("Element screenshot saved successfully.")

finally:
    driver.quit()
