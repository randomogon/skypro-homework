from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    """Класс страницы корзины интернет-магазина."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует драйвер и явное ожидание."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def get_product_names(self) -> list[str]:
        """Возвращает список названий товаров в корзине."""
        self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "cart_item")
            )
        )

        products = self.driver.find_elements(
            By.CLASS_NAME, "inventory_item_name"
        )

        return [product.text for product in products]

    def checkout(self) -> None:
        """Переходит к оформлению заказа."""
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "checkout")
            )
        ).click()
