from store_sales import discounted_prices, revenue_by_category, top_products

SALES = [
    {"product": "juice", "category": "drinks", "units": 9, "price": 6000},
    {"product": "bread", "category": "bakery", "units": 30, "price": 1200},
    {"product": "coffee", "category": "drinks", "units": 12, "price": 4500},
    {"product": "cheese", "category": "dairy", "units": 4, "price": 15990},
    {"product": "cake", "category": "bakery", "units": 5, "price": 8500},
]


def test_revenue_by_category_adds_products_of_same_category():
    expected = {"drinks": 108000, "bakery": 78500, "dairy": 63960}
    assert revenue_by_category(SALES) == expected


def test_revenue_by_category_with_no_sales():
    assert revenue_by_category([]) == {}


def test_top_products_breaks_ties_alphabetically():
    assert top_products(SALES) == ["cheese", "coffee", "juice"]


def test_top_products_respects_n():
    assert top_products(SALES, n=1) == ["cheese"]


def test_discounted_prices_includes_exact_min_price():
    expected = {"juice": 5400.0, "cheese": 14391.0, "cake": 7650.0}
    assert discounted_prices(SALES, min_price=6000) == expected


def test_discounted_prices_rounds_to_two_decimals():
    assert discounted_prices(SALES, min_price=10000, pct=3.33) == {"cheese": 15457.53}