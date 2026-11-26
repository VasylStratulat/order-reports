from models import Order

def revenue(orders: list[Order]) -> int:
    paid = [order for order in orders if order.status == "paid"]
    return sum(order.total() for order in paid)

def count_by_status(orders: list[Order]) -> dict[str, int]:
    count = {}
    for order in orders:
        count[order.status] = count.get(order.status, 0) + 1
    return count

def top_customer(orders: list[Order]) -> tuple[str, int]:
    paid = [order for order in orders if order.status == "paid"]
    spent = {}
    for order in paid:
        spent[order.customer] = spent.get(order.customer, 0) + order.total()
    top = max(spent, key=lambda name: spent[name])
    return top, spent[top]

def top_orders(orders: list[Order], n: int = 3) -> list[Order]:
    by_total = sorted(orders, key=lambda order: order.total(), reverse=True)
    return by_total[:n] 