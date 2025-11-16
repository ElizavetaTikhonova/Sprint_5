from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *
from selenium.webdriver.chrome.webdriver import WebDriver
from helpers import Helper
from utils.steps import generate_random_string


class TestUserRegistrarion:
    def test_user_registration(self, driver: WebDriver):
        driver.find_element(*login_or_registration_button).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located((enter_button)))

        driver.find_element(*buttun_no_account).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located((title_registration)))

        random_email = Helper.random_email()
        driver.find_element(*input_email).send_keys(random_email)
        driver.find_element(*input_password).send_keys('Kbpf18021')
        driver.find_element(*input_submitPassword ).send_keys('Kbpf18021')
        driver.find_element(*button_create_acc).click()

        assert driver.find_element(*account_name).text == 'User.'
        assert driver.find_element(*account_img).is_displayed()

        
