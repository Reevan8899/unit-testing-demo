# Unit Testing & Coverage Demo

[![Python CI with Coverage](https://github.com/Reevan8899/unit-testing-demo/actions/workflows/ci.yml/badge.svg?branch=main&event=push)](https://github.com/Reevan8899/unit-testing-demo/actions/workflows/ci.yml)

Модуль расчёта скидок и доставки для практической работы № 13. Тесты на pytest проверяют классы эквивалентности, граничные значения и пары параметров доставки.

## Расчёт скидки

Базовая скидка составляет 0% до 1000, 5% от 1000, 10% от 5000 и 15% от 10000. VIP-статус добавляет 5 процентных пунктов. Максимальная скидка составляет 20%. Отрицательная сумма вызывает `ValueError`.

## Расчёт доставки

Пример использует фиксированные тарифы в условных денежных единицах. Базовый тариф составляет 100 при весе меньше 5 кг, 200 в диапазоне от 5 до 20 кг включительно и 350 при весе больше 20 кг. Надбавка за регион составляет 0 для `local`, 150 для `country` и 500 для `international`. Экспресс-доставка добавляет 250. Вес должен быть конечным и строго положительным, регион выбирается из указанных трёх значений.

## Запуск тестов

```sh
python -m pip install -r requirements.txt
python -m pytest tests/ -v
python -m pytest tests/ --cov=app --cov-branch --cov-report=term-missing --cov-report=html --cov-fail-under=80
```

Таблица покрытия появляется в терминале. Детализацию по строкам и ветвям можно открыть в `htmlcov/index.html`. Команда `python -m app.discounts` выводит скидку для VIP-заказа на 10000. Измерение покрытия исключает этот демонстрационный блок с помощью `# pragma: no cover`.

GitHub Actions запускает тесты при push в `main` и в pull request в эту ветку. Минимальное покрытие составляет 80%. Артефакт `coverage-report` содержит HTML-отчёт, доступный на странице запуска.
