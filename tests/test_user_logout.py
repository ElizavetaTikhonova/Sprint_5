from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.steps import user_login
from locators.locators import *


class TestUserLogout:
    def test_user_logout(self,driver: WebDriver):
        user_login(driver)
        
        driver.find_element(*button_exit).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located((login_or_registration_button)))
       
        account_name_elements = driver.find_elements(*account_name)
        account_img_elements = driver.find_elements(*account_img)

        assert len(account_name_elements) == 0
        assert len(account_img_elements) == 0
        assert driver.find_element(*login_or_registration_button).text == 'Вход и регистрация'




