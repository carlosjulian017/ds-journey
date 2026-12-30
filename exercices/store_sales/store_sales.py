SALES = [
    {"product": "juice",  "category": "drinks", "units": 9,  "price": 6000},
    {"product": "bread",  "category": "bakery", "units": 30, "price": 1200},
    {"product": "coffee", "category": "drinks", "units": 12, "price": 4500},
    {"product": "cheese", "category": "dairy",  "units": 4,  "price": 15990},
    {"product": "cake",   "category": "bakery", "units": 5,  "price": 8500},
]

def revenue_by_category(sales:list)->dict:
    revenue_by_category = {}
    for sale in sales:
        if sale["category"] in revenue_by_category:
            revenue_by_category[sale["category"]] += sale["units"] * sale["price"]
        else:
            revenue_by_category[sale["category"]] = sale["units"] * sale["price"]
    return revenue_by_category

def top_products(sales:list, n:int = 3)->list:
    revenue_by_product = {}
    for sale in sales:
        if sale["product"] in revenue_by_product:
            revenue_by_product[sale["product"]] += sale["units"] * sale["price"]
        else:
            revenue_by_product[sale["product"]] = sale["units"] * sale["price"]
    order_top_products = dict(sorted(revenue_by_product.items(), key=lambda item: (-item[1], item[0])))
    return list(order_top_products.keys())[:n]

def discounted_prices(sales:list, min_price:float, pct:int=10)->dict:
    return {sale["product"]: round(sale["price"] - (sale["price"] * pct / 100), 2) for sale in sales if sale["price"] >= min_price}