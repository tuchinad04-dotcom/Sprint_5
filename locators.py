from selenium.webdriver.common.by import By

# Главная страница и шапка
CONSTRUCTOR_LINK = (By.XPATH, "//a[contains(., 'Конструктор')]")  # Ссылка «Конструктор»
PERSONAL_ACCOUNT_LINK = (By.XPATH, "//a[contains(., 'Личный Кабинет')]")  # Ссылка «Личный кабинет»
LOGO = (By.XPATH, "//*[contains(@class, 'AppHeader_logo') or contains(@class, 'logo')]")  # Логотип Stellar Burgers
LOGIN_TO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(., 'Войти в аккаунт')]")  # Кнопка входа на главной

# Формы авторизации
NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")  # Поле «Имя»
EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # Поле Email
PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # Поле пароля
LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")  # Кнопка «Войти»
REGISTER_BUTTON = (By.XPATH, "//button[contains(., 'Зарегистрироваться')]")  # Кнопка регистрации
REGISTER_LINK = (By.XPATH, "//a[contains(., 'Зарегистрироваться')]")  # Ссылка на регистрацию
LOGIN_LINK = (By.XPATH, "//a[contains(., 'Войти')]")  # Ссылка на вход
FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(., 'Восстановить пароль')]")  # Ссылка восстановления пароля
LOGOUT_BUTTON = (By.XPATH, "//button[contains(., 'Выход') or contains(., 'Выйти')]")  # Кнопка выхода

# Конструктор
BUNS_TAB = (By.XPATH, "//*[self::span or self::div][normalize-space()='Булки']")  # Вкладка «Булки»
SAUCES_TAB = (By.XPATH, "//*[self::span or self::div][normalize-space()='Соусы']")  # Вкладка «Соусы»
FILLINGS_TAB = (By.XPATH, "//*[self::span or self::div][normalize-space()='Начинки']")  # Вкладка «Начинки»
CURRENT_TAB = (By.XPATH, "//*[contains(@class, 'tab_tab_type_current')]")  # Активная вкладка конструктора

# Сообщения и заголовки
LOGIN_HEADING = (By.XPATH, "//*[self::h1 or self::h2][contains(., 'Вход')]")  # Заголовок формы входа
REGISTRATION_HEADING = (By.XPATH, "//*[self::h1 or self::h2][contains(., 'Регистрация')]")  # Заголовок регистрации
PASSWORD_ERROR = (By.XPATH, "//*[contains(., 'Некорректный пароль')]")  # Ошибка некорректного пароля
PROFILE_HEADING = (By.XPATH, "//*[contains(., 'Личный кабинет')]")  # Заголовок личного кабинета
