import pytest
from selenium import webdriver
from data import Urls


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(3)
    driver.get(Urls.DOSKA_URL)

    yield driver
    
    driver.quit()
    
