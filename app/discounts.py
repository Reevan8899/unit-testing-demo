"""Расчёт скидок и стоимости доставки."""

from math import isfinite

REGION_SURCHARGE = {"local": 0.0, "country": 150.0, "international": 500.0}


def calculate_discount(amount: float, is_vip: bool) -> float:
    """Возвращает процент скидки по сумме заказа и статусу VIP."""
    if amount < 0:
        raise ValueError("Сумма заказа не может быть отрицательной")

    if amount < 1000:
        discount = 0.0
    elif amount < 5000:
        discount = 5.0
    elif amount < 10000:
        discount = 10.0
    else:
        discount = 15.0

    if is_vip:
        discount += 5.0
    return min(discount, 20.0)


def calculate_shipping(weight: float, region: str, is_express: bool) -> float:
    """Возвращает стоимость доставки по весу в килограммах и региону."""
    if not isfinite(weight) or weight <= 0:
        raise ValueError("Вес должен быть конечным положительным числом")
    if region not in REGION_SURCHARGE:
        raise ValueError("Неизвестный регион доставки")

    if weight < 5:
        base = 100.0
    elif weight <= 20:
        base = 200.0
    else:
        base = 350.0

    express_fee = 250.0 if is_express else 0.0
    return base + REGION_SURCHARGE[region] + express_fee


if __name__ == "__main__":  # pragma: no cover
    print(calculate_discount(10_000.0, True))
