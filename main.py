from parser import load_orders
from reports import revenue, count_by_status, top_customer, top_orders


def main() -> None:
    orders, skipped = load_orders("orders.txt")
    print(f"Loaded {len(orders)} orders, skipped {skipped}")
    print()
    print(f"Revenue: {revenue(orders)} UAH")
    print()
    print("Orders by status:")
    for status, count in count_by_status(orders).items():
        print(f"  {status}: {count}")
    print()

    name, amount = top_customer(orders)
    print(f"Top customer: {name} ({amount} UAH)")

    print()
    print("Top 3 orders:")
    for order in top_orders(orders):
        print(f"  {order}")


if __name__ == "__main__":
    main()