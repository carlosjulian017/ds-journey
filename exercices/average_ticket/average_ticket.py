def average_ticket(orders: list[tuple], min_orders: int = 1)->dict[str: float]:
    """
    Calculate the average price paid by ticket given a list of orders
    """
    if len(orders) == 0:
        raise ValueError("The list can't be empty")
    cities = {}
    for city, amount in orders:
        if amount < 0:
            raise ValueError("The amount can't be negative")
        if city in cities:
            cities[city]["quantity"], cities[city]["total"] = cities[city]["quantity"] + 1, cities[city]["total"] +amount
        else:
            cities[city] = {"quantity" : 1, "total" : amount}
    return {city : round(info["total"] / info["quantity"], 3) for city, info in cities.items() if info["quantity"] >= min_orders}

print( average_ticket([("Bogota", 10), ("Bogota", 2)], 2))