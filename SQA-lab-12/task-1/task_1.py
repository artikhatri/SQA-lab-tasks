from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import os

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

try:
    # 1. Name (First Name & Last Name) 
    driver.find_element(By.ID, "firstName").send_keys("Arti")
    driver.find_element(By.ID, "lastName").send_keys("Bai")

    # 2. Email
    driver.find_element(By.ID, "userEmail").send_keys("artikhatri06@example.com")

    # 3. Gender (Male = gender-radio-1, Female = gender-radio-2, Other = gender-radio-3)
    female_radio = driver.find_element(By.ID, "gender-radio-2")
    driver.execute_script("arguments[0].click();", female_radio)

    # 4. Mobile (10 Digits)
    driver.find_element(By.ID, "userNumber").send_keys("03253839968")

    # 5. Date of Birth (Select All karke nayi date likhna)
    dob = driver.find_element(By.ID, "dateOfBirthInput")
    dob.send_keys(Keys.CONTROL + "a")
    dob.send_keys("15 Jun 2004")
    dob.send_keys(Keys.ENTER)

    # 6. Subjects (Autocomplete input)
    subjects = driver.find_element(By.ID, "subjectsInput")
    subjects.send_keys("Maths")
    time.sleep(0.5)
    subjects.send_keys(Keys.ENTER)
    subjects.send_keys("Computer Science")
    time.sleep(0.5)
    subjects.send_keys(Keys.ENTER)

    # 7. Hobbies (Sports = hobbies-checkbox-1, Reading = 2, Music = 3)
    hobby_sports = driver.find_element(By.ID, "hobbies-checkbox-1")
    driver.execute_script("arguments[0].click();", hobby_sports)
    hobby_reading = driver.find_element(By.ID, "hobbies-checkbox-2")
    driver.execute_script("arguments[0].click();", hobby_reading)

    # 8. Picture Upload (Kisi bhi image ka full path dein, filhal ek dummy file banayi hai)
    sample_img = os.path.abspath("test_pic.png")
    with open(sample_img, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n") # Dummy file taake error na aaye
    driver.find_element(By.ID, "uploadPicture").send_keys(sample_img)

    # 9. Current Address
    driver.find_element(By.ID, "currentAddress").send_keys("House 777, new Town, Karachi")

    # 10. State and City (React Dropdowns)
    state_input = driver.find_element(By.ID, "react-select-3-input")
    state_input.send_keys("NCR")
    state_input.send_keys(Keys.ENTER)
    time.sleep(0.5)

    city_input = driver.find_element(By.ID, "react-select-4-input")
    city_input.send_keys("Karachi")
    city_input.send_keys(Keys.ENTER)

    # 11. Submit Button
    submit_btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
    time.sleep(1)
    driver.execute_script("arguments[0].click();", submit_btn)
    print("Form successfully fill aur submit ho gaya!")

except Exception as e:
    print("Error:", e)

# 2 minute (120 seconds) tak browser open rakhein
time.sleep(120)