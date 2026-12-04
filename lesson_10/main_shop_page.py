from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainShopPage:
    """Класс главной страницы интернет-магазина."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует драйвер и явное ожидание."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def add_product(self, product_id: str) -> None:
        """Добавляет товар в корзину по ID кнопки."""
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, product_id)
            )
        ).click()

    def open_cart(self) -> None:
        """Открывает страницу корзины."""
        self.wait.until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "shopping_cart_link")
            )
        ).click()
