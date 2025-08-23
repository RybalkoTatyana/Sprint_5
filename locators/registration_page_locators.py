from selenium.webdriver.common.by import By


class RegistrationPageLocators:
    """Локаторы для страницы регистрации."""

    # Кнопка "Вход и регистрация"
    login_registration_button = By.XPATH, "//button[contains(text(), 'Вход и регистрация')]"

    # Кнопка "Нет аккаунта"
    no_account_button = By.XPATH, "//button[text()='Нет аккаунта']"

    # Поле "Email"
    email_field = By.NAME, "email"

    # Поле "Пароль"
    password_field = By.NAME, "password"

    # Поле "Повторите пароль"
    confirm_password_field = By.NAME, "submitPassword"

    # Поле "Email" подсвечено красным
    email_field_error = By.XPATH, "(//div[contains(@class, 'input_inputError')])[1]"

    # Поле "Пароль" подсвечено красным
    password_field_error = By.XPATH, "(//div[contains(@class, 'input_inputError')])[2]"

    # Поле "Повторите пароль" подсвечено красным
    confirm_password_field_error = By.XPATH, "(//div[contains(@class, 'input_inputError')])[3]"

    # Кнопка "Войти"
    login_button = By.XPATH, "//button[text()='Войти']"

    # Кнопка "Выйти"
    logout_button = By.XPATH, "//button[text()='Выйти']"

    # Кнопка "Создать аккаунт"
    create_account_button = By.XPATH, "//button[text()='Создать аккаунт']"

    # Сообщение об ошибке под полем Email
    email_error_message = By.XPATH, "//span[text()='Ошибка']"

    # Модальное окно с заголовком «Чтобы разместить объявление, авторизуйтесь»
    modal_window_with_message = By.XPATH, "//h1[@class='h1']"

    # Аватар пользователя (после успешной регистрации)
    user_avatar = By.XPATH, '//button[contains(@class, "circleSmall")]'

    # Имя пользователя (после успешной регистрации)
    user_name = By.XPATH, "//h3[@class='profileText name']"

    # Прогрузка профиля
    home_page = By.XPATH, "//*[contains(@class, 'homePage_homepage')]"

    # Главная страница
    main_page_url = "https://qa-desk.stand.praktikum-services.ru/"