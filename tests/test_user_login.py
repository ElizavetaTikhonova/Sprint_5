from locators.locators import *
from utils.steps import user_login
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *


class TestUserLogin:

    def test_user_login(self, driver):
        user_login(driver)

        assert driver.find_element(*account_name).text == 'User.'
        assert driver.find_element(*account_img).is_displayed()

    def test_user_login_with_incorrect_email(self,driver):
        driver.find_element(*login_or_registration_button).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(enter_button))
        
        driver.find_element(*buttun_no_account).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located((title_registration)))
        
        driver.find_element(*input_email).send_keys('tihonova_241gmail.com')
        driver.find_element(*button_create_acc).click()

        assert driver.find_element(*text_error).text == 'Ошибка' 

    
        border_color_pasword = driver.find_element(*input_password_holder).value_of_css_property('border-color')
        assert border_color_pasword == 'rgb(255, 105, 114)'

        border_color_submitPassword = driver.find_element(*input_submitPassword_holder).value_of_css_property('border-color')
        assert border_color_submitPassword == 'rgb(255, 105, 114)'
