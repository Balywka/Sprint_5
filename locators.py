from selenium.webdriver.common.by import By

class Locators:
    PAGE_URL = "https://stellarburgers.nomoreparties.site/"# URL главной страницы
    LOGIN_URL = "https://stellarburgers.nomoreparties.site/login"# URL главной страницы входа

    # регистрация личного кабинета
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']")  # Кнопка "Личный кабинет" на главной странице
    REGISTER_LINK = (By.LINK_TEXT, "Зарегистрироваться")  # ссылка - зарегистрироваться
    NAME_REG = (By.XPATH, ".//label[text()='Имя']/following::input[1]")  # имя в форме регистрации
    EMAIL_REG = (By.XPATH, ".//label[text()='Email']/following::input[1]") # емайл в форме регистрации
    PASSWORD_REG = (By.XPATH, ".//label[text()='Пароль']/following::input[1]")  # пароль в форме регистрации
    BUTTON_REG = (By.XPATH, "//button[text()='Зарегистрироваться']")  # Кнопка зарегистрироваться в форме регистрации
    PASSWORD_ERROR = (By.XPATH, "//p[text()='Некорректный пароль']")  # Сообщение об ошибке при вводе короткого пароля при регистрации

    # вход в личный кабинет
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")  # кнопка войти на главной странице
    INPUT_EMAIL_LOGIN = (By.XPATH, "//input[@name='name']")  # поле для ввода емейл в форме входа (исправлена ошибка: было @name='name')
    INPUT_PASSWORD_LOGIN = (By.XPATH, "//input[@type='password']")  # поле для ввода пароля в форме входа
    LOGIN_BUTTON_FORM = (By.XPATH, "//button[text()='Войти']")  # Кнопка для отправки формы входа

    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Восстановить пароль")  # Ссылка восстановления
    LOGIN_LINK_ON_PAGES = (By.LINK_TEXT, "Войти")  # Общая ссылка "Войти"
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")  # Кнопка выхода
    LOGO_LINK = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]//a[@href='/']")  # ссылка переход на главную страницу

   # навигация
    CONSTRUCTOR_LINK = (By.XPATH, "//a[@href='/']//p[text()='Конструктор']/..")  # Ссылка для перехода к конструктору (корректный локатор)
    BUNS_LINK = (By.XPATH, "//div[contains(@class, 'tab_tab') and .//span[text()='Булки']]") # Ссылка для перехода к булкам
    SAUCES_LINK = (By.XPATH, "//div[contains(@class, 'tab_tab') and .//span[text()='Соусы']]")  # Ссылка для перехода к соусам
    FILLINGS_LINK = (By.XPATH, "//div[contains(@class, 'tab_tab') and .//span[text()='Начинки']]") # Ссылка для перехода к начинкам