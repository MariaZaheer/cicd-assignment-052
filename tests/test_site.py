import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = os.environ.get("BASE_URL", "http://localhost:8090")


@pytest.fixture
def driver():
    options = Options()
    options.binary_location = "/usr/bin/chromium"
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,800")
    options.add_argument("--user-data-dir=/tmp/chrome-profile")
    drv = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=options)
    yield drv
    drv.quit()


def test_title_contains_roll(driver):
    driver.get(BASE_URL)
    assert "052" in driver.title


def test_heading_and_student_info(driver):
    driver.get(BASE_URL)
    assert driver.find_element(By.ID, "main-heading").text == "Automated CI/CD Web App"
    assert "052" in driver.find_element(By.ID, "student-info").text


def test_button_click_message(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "msg-btn").click()
    WebDriverWait(driver, 5).until(
        EC.text_to_be_present_in_element((By.ID, "btn-output"), "Button clicked successfully!")
    )
    assert driver.find_element(By.ID, "btn-output").text == "Button clicked successfully!"


def test_textbox_and_submit_button(driver):
    driver.get(BASE_URL)
    box = driver.find_element(By.ID, "user-input")
    box.clear()
    box.send_keys("Testing CI/CD 052")
    driver.find_element(By.ID, "submit-btn").click()
    WebDriverWait(driver, 5).until(
        EC.text_to_be_present_in_element((By.ID, "submitted-output"), "Testing CI/CD 052")
    )
    assert driver.find_element(By.ID, "submitted-output").text == "Testing CI/CD 052"
    driver.save_screenshot("screenshot.png")
