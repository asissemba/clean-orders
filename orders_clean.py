import csv
import sys
from typing import TypedDict

DISCOUNT_THRESHOLD_MEDIUM = 5
DISCOUNT_THRESHOLD_HIGH = 10
DISCOUNT_RATE_MEDIUM = 0.05
DISCOUNT_RATE_HIGH = 0.10

REQUIRED_COLUMNS = {"product", "unit_price", "quantity"}


class Order(TypedDict):
    product: str
    unit_price: float
    quantity: int


class OrderResult(TypedDict):
    product: str
    unit_price: float
    quantity: int
    subtotal: float
    discount: float
    total: float


def load_orders(file_path: str) -> list[Order]:
    """Load orders from a CSV file."""
    try:
        with open(file_path, newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)

            if reader.fieldnames is None:
                raise ValueError("CSV file is missing required columns.")

            missing_columns = REQUIRED_COLUMNS - set(reader.fieldnames)
            if missing_columns:
                missing = ", ".join(sorted(missing_columns))
                raise ValueError(f"CSV file is missing required columns: {missing}")

            orders: list[Order] = []
            for row in reader:
                orders.append(
                    {
                        "product": row["product"],
                        "unit_price": float(row["unit_price"]),
                        "quantity": int(row["quantity"]),
                    }
                )
            return orders
    except FileNotFoundError:
        raise FileNotFoundError(f"CSV file not found: {file_path}") from None


def calculate_order(order: Order) -> OrderResult:
    """Calculate subtotal, discount, and final total for one order."""
    subtotal = order["unit_price"] * order["quantity"]

    if order["quantity"] > DISCOUNT_THRESHOLD_HIGH:
        discount = subtotal * DISCOUNT_RATE_HIGH
    elif order["quantity"] > DISCOUNT_THRESHOLD_MEDIUM:
        discount = subtotal * DISCOUNT_RATE_MEDIUM
    else:
        discount = 0.0

    return {
        "product": order["product"],
        "unit_price": order["unit_price"],
        "quantity": order["quantity"],
        "subtotal": subtotal,
        "discount": discount,
        "total": subtotal - discount,
    }


def calculate_orders(orders: list[Order]) -> list[OrderResult]:
    """Calculate all orders."""
    return [calculate_order(order) for order in orders]


def format_results(results: list[OrderResult]) -> str:
    """Format order results and the grand total."""
    lines: list[str] = []
    grand_total = 0.0

    for result in results:
        lines.append(f"{result['product']}: ${round(result['total'], 2)}")
        grand_total += result["total"]

    lines.append(f"Grand total: ${round(grand_total, 2)}")
    return "\n".join(lines)


def main() -> None:
    """Run the order processing program."""
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 orders_clean.py <csv_file>")

    orders = load_orders(sys.argv[1])
    results = calculate_orders(orders)
    print(format_results(results))


if __name__ == "__main__":
    main()
