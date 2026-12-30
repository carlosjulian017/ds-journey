import pytest

from average_ticket import average_ticket


def test_get_average():
    assert average_ticket([("Bogota", 10), ("Bogota", 20), ("Medellin", 5), ("Medellin", 55)], 1) == {"Bogota": 15.00, "Medellin": 30.00}

def test_average_city_with_exact_min_orders():
    assert average_ticket([("Bogota", 10), ("Bogota", 2)], 2) == {"Bogota": 6.00}

def test_average_city_with_less_min_orders():
    assert average_ticket([("Bogota", 10), ("Bogota", 2)], 4) == {}

def test_empty_test_average():
    with pytest.raises(ValueError):
        average_ticket([])

def test_negative_test_average():
    with pytest.raises(ValueError, match="The amount can't be negative"):
        average_ticket([("Bogota", -1010), ("Bogota", 2)], 4)

def test_zero_test_average():
       assert average_ticket([("Bogota", 0), ("Bogota", 10)]) == {"Bogota": 5.00}

def test_average_is_rounded_to_two_decimals():
    assert average_ticket([("Cali", 10), ("Cali", 0), ("Cali", 0)]) == {"Cali": 3.33}
