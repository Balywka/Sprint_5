TEST_NAME = "Valentina Osipova"
SHORT_PASSWORD = "12345"

# Для параметризации вкладок конструктора
CONSTRUCTOR_SECTIONS = [
    ("Булки", "//div[contains(@class, 'tab_tab') and .//span[text()='Булки']]"),
    ("Соусы", "//div[contains(@class, 'tab_tab') and .//span[text()='Соусы']]"),
    ("Начинки", "//div[contains(@class, 'tab_tab') and .//span[text()='Начинки']]")
]