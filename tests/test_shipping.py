from itertools import product

import pytest
from allpairspy import AllPairs

from app.discounts import calculate_shipping

STANDARD_FEES = {
    2.0: {"local": 100.0, "country": 250.0, "international": 600.0},
    12.0: {"local": 200.0, "country": 350.0, "international": 700.0},
    25.0: {"local": 350.0, "country": 500.0, "international": 850.0},
}
PARAMETER_VALUES = (tuple(STANDARD_FEES), ("local", "country", "international"), (False, True))
PAIRWISE_CASES = list(AllPairs(PARAMETER_VALUES))


@pytest.mark.parametrize(("weight", "region", "is_express"), PAIRWISE_CASES)
def test_shipping_pairwise(weight, region, is_express):
    expected = STANDARD_FEES[weight][region] + (250.0 if is_express else 0.0)
    assert calculate_shipping(weight, region, is_express) == expected


@pytest.mark.parametrize(("first", "second"), [(0, 1), (0, 2), (1, 2)])
def test_pairwise_cases_cover_all_parameter_pairs(first, second):
    expected = set(product(PARAMETER_VALUES[first], PARAMETER_VALUES[second]))
    actual = {(case[first], case[second]) for case in PAIRWISE_CASES}
    assert actual == expected


@pytest.mark.parametrize(
    ("weight", "expected"), [(4.99, 100.0), (5.0, 200.0), (20.0, 200.0), (20.01, 350.0)]
)
def test_shipping_weight_boundaries(weight, expected):
    assert calculate_shipping(weight, "local", False) == expected


@pytest.mark.parametrize("weight", [-0.01, 0.0, float("inf"), float("nan")])
def test_invalid_weight_raises_error(weight):
    with pytest.raises(ValueError, match="Вес должен быть конечным положительным числом"):
        calculate_shipping(weight, "local", False)


def test_unknown_region_raises_error():
    with pytest.raises(ValueError, match="Неизвестный регион доставки"):
        calculate_shipping(2.0, "unknown", False)
