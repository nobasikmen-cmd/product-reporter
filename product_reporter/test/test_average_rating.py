import pytest
from reports.average_rating import generate_average_rating_report


def test_average_rating_basic():
    data = [
        {'brand': 'apple', 'rating': 4.9},
        {'brand': 'apple', 'rating': 4.7},
        {'brand': 'samsung', 'rating': 4.8},
    ]
    result = generate_average_rating_report(data)
    expected = [
        {'brand': 'apple', 'average_rating': 4.80},
        {'brand': 'samsung', 'average_rating': 4.80},
    ]
    assert result == expected


def test_average_rating_single_item():
    data = [{'brand': 'xiaomi', 'rating': 4.6}]
    result = generate_average_rating_report(data)
    assert result == [{'brand': 'xiaomi', 'average_rating': 4.60}]


def test_average_rating_sorting():
    data = [
        {'brand': 'a', 'rating': 4.0},
        {'brand': 'b', 'rating': 5.0},
        {'brand': 'c', 'rating': 3.0},
    ]
    result = generate_average_rating_report(data)
    expected_brands = ['b', 'a', 'c']
    assert [r['brand'] for r in result] == expected_brands


def test_real_data_from_products1():
    data = [
        {'brand': 'apple', 'rating': 4.9},
        {'brand': 'samsung', 'rating': 4.8},
        {'brand': 'xiaomi', 'rating': 4.6},
        {'brand': 'apple', 'rating': 4.7},
        {'brand': 'samsung', 'rating': 4.2},
    ]
    result = generate_average_rating_report(data)
    expected = [
        {'brand': 'apple', 'average_rating': 4.80},
        {'brand': 'xiaomi', 'average_rating': 4.60},
        {'brand': 'samsung', 'average_rating': 4.50},
    ]
    assert result == expected