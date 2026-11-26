from models import Order

def parse_order(line: str) -> Order | None:
    parts = line.split(";")
    if len(parts) != 6:
        return None
    else:
        return Order(int(parts[0]), parts[1], parts[2], int(parts[3]), 
                    int(parts[4]), parts[5])
    
def load_orders(path: str) -> tuple[list[Order], int]:
    orders = []
    skipped = 0
    with open(path) as f:
        for line in f:
            order = parse_order(line.strip())
            if order is None:
                skipped += 1
            else:
                orders.append(order)
    return orders, skipped