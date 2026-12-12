
import unittest
from selenium import webdriver
from datetime import datetime

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        try:
            # Verify Google page title
            self.assertIn("Google", self.driver.title)

        except AssertionError:
            # Generate timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            # Save failure screenshot
            filename = f"failure_screenshot_{timestamp}.png"

            self.driver.save_screenshot(filename)

            print("Failure screenshot saved:", filename)

            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
