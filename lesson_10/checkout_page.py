from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    """Класс страницы оформления заказа."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует драйвер и явное ожидание."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def fill_customer_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """Заполняет имя, фамилию и почтовый индекс покупателя."""
        self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "first-name")
            )
        ).send_keys(first_name)

        self.driver.find_element(
            By.ID, "last-name"
        ).send_keys(last_name)

        self.driver.find_element(
            By.ID, "postal-code"
        ).send_keys(postal_code)

    def continue_checkout(self) -> None:
        """Переходит к итоговой странице заказа."""
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "continue")
            )
        ).click()

    def get_total(self) -> str:
        """Возвращает итоговую стоимость заказа в виде строки."""
        total_element = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "summary_total_label")
            )
        )

        return total_element.text.strip()
