import pytest

from app.discounts import calculate_discount


@pytest.mark.parametrize(
    ("amount", "is_vip", "expected"),
    [
        (500, False, 0),
        (2500, True, 10),
        (7500, True, 15),
        (15000, True, 20),
    ],
)
def test_equivalence_classes(amount, is_vip, expected):
    assert calculate_discount(amount, is_vip) == expected


@pytest.mark.parametrize("amount", [-100, -0.01])
def test_negative_amount_raises_error(amount):
    with pytest.raises(ValueError, match="Сумма заказа не может быть отрицательной"):
        calculate_discount(amount, False)


@pytest.mark.parametrize(
    ("amount", "is_vip", "expected"),
    [
        (0.0, False, 0),
        (0.0, True, 5),
        (999.99, False, 0),
        (1000.0, False, 5),
        (1000.01, False, 5),
        (4999.99, False, 5),
        (5000.0, False, 10),
        (5000.01, False, 10),
        (9999.99, False, 10),
        (10000.0, False, 15),
        (10000.01, False, 15),
        (10000.0, True, 20),
    ],
)
def test_boundary_values(amount, is_vip, expected):
    assert calculate_discount(amount, is_vip) == expected
