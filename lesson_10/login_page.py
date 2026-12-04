from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """Класс страницы авторизации интернет-магазина."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует драйвер и явное ожидание."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self) -> None:
        """Открывает страницу авторизации SauceDemo."""
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username: str, password: str) -> None:
        """Выполняет вход с указанным логином и паролем."""
        self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "user-name")
            )
        ).send_keys(username)

        self.driver.find_element(
            By.ID, "password"
        ).send_keys(password)

        self.driver.find_element(
            By.ID, "login-button"
        ).click()
