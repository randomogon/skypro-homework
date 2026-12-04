# Домашнее задание №10 — Allure

## Описание проекта

Автоматизированные UI-тесты с использованием Selenium,
Pytest, PageObject и Allure.

## Требования

- Python 3.12
- Google Chrome
- Mozilla Firefox
- Java 17
- Allure Commandline

## Установка зависимостей

```bash
python -m pip install selenium pytest allure-pytest flake8
```

## Запуск тестов с формированием результатов Allure

```bash
python -m pytest lesson_10 -v --alluredir=lesson_10/allure-results --clean-alluredir
```

## Просмотр отчёта Allure

```bash
allure serve lesson_10/allure-results
```

## Генерация HTML-отчёта

```bash
allure generate lesson_10/allure-results -o lesson_10/allure-report --clean
```

## Открытие HTML-отчёта

```bash
allure open lesson_10/allure-report
```

## Проверка соответствия PEP8

```bash
python -m flake8 lesson_10
```

## Тестовые сценарии

- Проверка результата вычисления калькулятора.
- Проверка состава корзины и итоговой стоимости заказа.

Все команды выполняются из корневой папки проекта.