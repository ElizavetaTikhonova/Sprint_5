from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *
from data import TestData
import random
import string


def user_login(driver):
        driver.find_element(*login_or_registration_button).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(enter_button))

        driver.find_element(*input_email).send_keys(TestData.EMAIL)
        driver.find_element(*input_password).send_keys(TestData.PASSWORD)
        driver.find_element(*login_button).click()

        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(account_name))

def generate_random_string(length):
    characters = string.ascii_lowercase + string.digits
    return "".join(random.choice(characters) for i in range(length))