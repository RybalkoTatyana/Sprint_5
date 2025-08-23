from selenium.webdriver.common.by import By

class CreateAdPageLocators:
    """Локаторы для страницы создания объявления."""

    # Кнопка "Разместить объявление"
    post_an_ad_button = By.XPATH, "//*[text()='Разместить объявление']"

    # Название товара
    product_name = By.XPATH, "//input[@name='name']"

    # Описание товара
    product_description = By.XPATH, "//textarea[@name='description']"

    # Стоимость товара
    product_price = By.XPATH, "//input[@name='price']"

    # Dropdown "Город"
    dropdown_city = By.XPATH, "(//button[contains(@class, 'dropDownMenu_arrowDown')])[2]"

    # Выбор города (Санкт-Петербург)
    select_city = By.XPATH, "//span[text()='Санкт-Петербург']"

    # Dropdown "Категории"
    dropdown_categories = By.XPATH, "(//button[contains(@class, 'dropDownMenu_arrowDown')])[1]"

    # Выбор категории (Хобби)
    select_categories = By.XPATH, "//span[text()='Хобби']"

    # RabioButton "Состояние товара" Б/У
    product_status = By.XPATH, "//div[contains(@class, 'radioUnput_inputRegular')]"

    # Кнопка "Опубликовать"
    publish_button = By.XPATH, "//button[text()='Опубликовать']"

    # Название объявления в разделе "Мои объявления"
    name_product_home = By.XPATH, "//h2[text()='Гитара']"