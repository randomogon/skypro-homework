import allure
from selenium import webdriver
from calculator_page import CalculatorPage


@allure.title("Проверка работы калькулятора")
@allure.description(
    "Проверка сложения чисел 7 и 8 с задержкой 45 секунд."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_calculator() -> None:
    driver = webdriver.Chrome()

    try:
        calculator = CalculatorPage(driver)

        with allure.step("Открыть страницу калькулятора"):
            calculator.open()

        with allure.step("Установить задержку 45 секунд"):
            calculator.set_delay(45)

        with allure.step("Ввести выражение 7 + 8"):
            calculator.click_button("7")
            calculator.click_button("+")
            calculator.click_button("8")

        with allure.step("Нажать кнопку равно"):
            calculator.click_button("=")

        with allure.step("Дождаться результата вычисления"):
            result = calculator.get_result("15")

        with allure.step("Проверить, что результат равен 15"):
            assert result == "15", (
                f"Ожидали результат 15, получили {result}"
            )

    finally:
        with allure.step("Закрыть браузер"):
            driver.quit()
