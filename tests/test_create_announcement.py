import os

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

from locators.locators import *
from utils.steps import user_login
from helpers import Helper


class TestCreateAnnouncement:
    def test_create_announcement_authorized_user(self, driver):
        user_login(driver)
        driver.find_element(*button_create_announcement).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located((title_new_announcement)))

        img_path = os.path.abspath('./resources/test_img.jpg')
        driver.find_element(*add_img).send_keys(img_path)
        announcement_name = Helper.random_string()
        driver.find_element(*input_name).send_keys(announcement_name)
        
        dropdown = driver.find_element(*category_dropdown_button)
        dropdown.click()
        category = category_selector('Технологии')
        driver.find_element(*category).click()
        
        driver.find_element(*radio_button_not_new).click()

        driver.find_element(*city_dropdown_button).click()
        city = city_selector('Екатеринбург')
        driver.find_element(*city).click

        driver.find_element(*input_description).send_keys('Новая пробирка для взятия крови')
        driver.find_element(*input_cost).send_keys('100')
        
        driver.find_element(*public_button).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(search_field))
        driver.find_element(*account_img).send_keys(Keys.ENTER)
        
        assert driver.find_element(*anoun_selector(announcement_name)).is_displayed()

    def test_create_announcement_not_authorizedUser(self, driver):
        driver.find_element(*button_create_announcement).click()
           
        assert driver.find_element(*title_not_auth).text == 'Чтобы разместить объявление, авторизуйтесь'        


        
