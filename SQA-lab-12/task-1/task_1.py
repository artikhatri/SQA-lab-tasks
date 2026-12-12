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
    
    driver.find_element(By.ID, "firstName").send_keys("Arti")
    driver.find_element(By.ID, "lastName").send_keys("bai")

    
    driver.find_element(By.ID, "userEmail").send_keys("artikhatri-6@example.com")

    female_radio = driver.find_element(By.ID, "gender-radio-1")
    driver.execute_script("arguments[0].click();", female_radio)

    
    driver.find_element(By.ID, "userNumber").send_keys("03253839968")

    
    dob = driver.find_element(By.ID, "dateOfBirthInput")
    dob.send_keys(Keys.CONTROL + "a")
    dob.send_keys("15 june 2004")
    dob.send_keys(Keys.ENTER)

    subjects = driver.find_element(By.ID, "subjectsInput")
    subjects.send_keys("English")
    time.sleep(0.5)
    subjects.send_keys(Keys.ENTER)
    subjects.send_keys("Computer Science")
    time.sleep(0.5)
    subjects.send_keys(Keys.ENTER)


    hobby_sports = driver.find_element(By.ID, "hobbies-checkbox-1")
    driver.execute_script("arguments[0].click();", hobby_sports)
    hobby_reading = driver.find_element(By.ID, "hobbies-checkbox-2")
    driver.execute_script("arguments[0].click();", hobby_reading)

    
    sample_img = os.path.abspath("test_pic.png")
    with open(sample_img, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n") 
    driver.find_element(By.ID, "uploadPicture").send_keys(sample_img)

    
    driver.find_element(By.ID, "currentAddress").send_keys("House 335, johar, Karachi")

    
    state_input = driver.find_element(By.ID, "react-select-3-input")
    state_input.send_keys("NCR")
    state_input.send_keys(Keys.ENTER)
    time.sleep(0.5)

    city_input = driver.find_element(By.ID, "react-select-4-input")
    city_input.send_keys("Karachi")
    city_input.send_keys(Keys.ENTER)


    submit_btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
    time.sleep(1)
    driver.execute_script("arguments[0].click();", submit_btn)
    print("Form successfully fill aur submit ho gaya!")

except Exception as e:
    print("Error:", e)


time.sleep(120)