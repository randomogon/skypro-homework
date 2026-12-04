import allure
from selenium import webdriver
from login_page import LoginPage
from main_shop_page import MainShopPage
from cart_page import CartPage
from checkout_page import CheckoutPage


@allure.title("Проверка оформления заказа в SauceDemo")
@allure.description(
    "Проверка добавления трёх товаров в корзину "
    "и итоговой стоимости заказа $58.29."
)
@allure.feature("Интернет-магазин")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop() -> None:
    driver = webdriver.Firefox()

    try:
        login = LoginPage(driver)
        shop = MainShopPage(driver)
        cart = CartPage(driver)
        checkout = CheckoutPage(driver)

        with allure.step("Открыть страницу авторизации"):
            login.open()

        with allure.step("Авторизоваться в магазине"):
            login.login("standard_user", "secret_sauce")

        with allure.step("Добавить рюкзак в корзину"):
            shop.add_product("add-to-cart-sauce-labs-backpack")

        with allure.step("Добавить футболку в корзину"):
            shop.add_product("add-to-cart-sauce-labs-bolt-t-shirt")

        with allure.step("Добавить комбинезон в корзину"):
            shop.add_product("add-to-cart-sauce-labs-onesie")

        with allure.step("Открыть корзину"):
            shop.open_cart()
            products = cart.get_product_names()

        with allure.step("Проверить состав корзины"):
            expected_products = [
                "Sauce Labs Backpack",
                "Sauce Labs Bolt T-Shirt",
                "Sauce Labs Onesie",
            ]

            assert sorted(products) == sorted(expected_products), (
                f"Неверные товары в корзине: {products}"
            )

        with allure.step("Перейти к оформлению заказа"):
            cart.checkout()

        with allure.step("Заполнить данные покупателя"):
            checkout.fill_customer_info(
                "Alex", "Tester", "12345"
            )

        with allure.step("Перейти к итоговой странице заказа"):
            checkout.continue_checkout()

        with allure.step("Получить итоговую стоимость"):
            total = checkout.get_total()

        with allure.step("Проверить итоговую стоимость $58.29"):
            assert total == "Total: $58.29", (
                f"Ожидали Total: $58.29, получили {total}"
            )

    finally:
        with allure.step("Закрыть браузер"):
            driver.quit()
