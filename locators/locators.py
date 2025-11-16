from selenium.webdriver.common.by import By

buttun_no_account = (By.XPATH, '//button[.="Нет аккаунта"]')
title_registration = (By.XPATH,'//h1[.="Зарегистрироваться"]')
input_email= (By.NAME, 'email')
input_password = (By.NAME, 'password')
input_submitPassword = (By.NAME, 'submitPassword')
input_submitPassword_holder = (By.XPATH,"//div[./input[@name='submitPassword']]")
button_create_acc= (By.XPATH, '//button[.="Создать аккаунт"]')
login_or_registration_button = (By.XPATH, '//button[.="Вход и регистрация"]')

text_error = (By.XPATH, '//span[.="Ошибка"]')
enter_button = (By.XPATH, '//h1[.="Войти"]')


input_password_holder = (By.XPATH, "//div[./input[@name='password']]")
login_button = (By.XPATH, '//button[.="Войти"]')
account_name = (By.XPATH,'//h3[.="User."]')
account_img = (By.XPATH, '//button[@class="circleSmall"]')
button_exit = (By.XPATH, '//button[.="Выйти"]')
button_create_announcement = (By.XPATH, '//button[.="Разместить объявление"]')
title_new_announcement = (By.XPATH, '//h1[.="Новое объявление"]')
add_img = (By.NAME, 'img1')
input_name = (By.NAME, 'name')
input_description = (By.XPATH,'//textarea[@name="description"]')
input_cost = (By.NAME, 'price')
title_not_auth = (By.XPATH, '//h1[.= "Чтобы разместить объявление, авторизуйтесь"]') 

radio_button_not_new = (By.XPATH, '//div[./label[.="Б/У"]]/div')

category_dropdown_button = (By.XPATH,'(//div[contains(@class, "dropDownMenu_dropMenu")])[1]//button' )

def category_selector(category):
    return (By.XPATH, f'//div[contains(@class, "dropDownMenu_optionsMobile")]/button[.="{category}"]')

city_dropdown_button = (By.XPATH,'(//div[contains(@class, "dropDownMenu_dropMenu")])[2]//button')
                        
def city_selector(city):
    return (By.XPATH, f'//div[contains(@class, "dropDownMenu_optionsMobile")]/button[.="{city}"]')

public_button = (By.XPATH, '//button[.="Опубликовать"]')       

def anoun_selector(name):
    return (By.XPATH, f'//h2[.="{name}"]')  

search_field = (By.XPATH,'//input[@placeholder="Я хочу купить..."]')        