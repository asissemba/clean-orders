import pytest

from orders_clean import (
    calculate_order,
    calculate_orders,
    format_results,
    load_orders,
)


def test_load_orders(tmp_path):
    csv_file = tmp_path / "orders.csv"
    csv_file.write_text(
        "product,unit_price,quantity\nWidget A,5.00,15\n",
        encoding="utf-8",
    )

    orders = load_orders(str(csv_file))

    assert orders == [
        {"product": "Widget A", "unit_price": 5.0, "quantity": 15}
    ]


def test_high_discount():
    order = {
        "product": "Widget",
        "unit_price": 10.0,
        "quantity": 15,
    }

    result = calculate_order(order)

    assert result["discount"] == 15.0
    assert result["total"] == 135.0


def test_medium_discount():
    order = {
        "product": "Widget",
        "unit_price": 10.0,
        "quantity": 6,
    }

    result = calculate_order(order)

    assert result["discount"] == 3.0
    assert result["total"] == 57.0


def test_no_discount():
    order = {
        "product": "Widget",
        "unit_price": 10.0,
        "quantity": 5,
    }

    result = calculate_order(order)

    assert result["discount"] == 0.0
    assert result["total"] == 50.0


def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_orders("missing.csv")


def test_missing_product_column(tmp_path):
    csv_file = tmp_path / "invalid.csv"
    csv_file.write_text(
        "unit_price,quantity\n10.00,5\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="product"):
        load_orders(str(csv_file))


def test_grand_total():
    orders = [
        {"product": "A", "unit_price": 5.0, "quantity": 15},
        {"product": "B", "unit_price": 12.5, "quantity": 3},
        {"product": "C", "unit_price": 2.25, "quantity": 8},
        {"product": "D", "unit_price": 45.0, "quantity": 12},
        {"product": "E", "unit_price": 0.99, "quantity": 2},
    ]

    results = calculate_orders(orders)
    output = format_results(results)

    assert output == (
        "A: $67.5\n"
        "B: $37.5\n"
        "C: $17.1\n"
        "D: $486.0\n"
        "E: $1.98\n"
        "Grand total: $610.08"
    )


def test_empty_csv_file(tmp_path):
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="required columns"):
        load_orders(str(csv_file))


def test_main_success(tmp_path):
    import subprocess
    import sys
    from pathlib import Path

    csv_file = tmp_path / "orders.csv"
    csv_file.write_text(
        "product,unit_price,quantity\nWidget A,5.00,15\n",
        encoding="utf-8",
    )

    script = Path(__file__).with_name("orders_clean.py")

    result = subprocess.run(
        [sys.executable, str(script), str(csv_file)],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert result.stdout == "Widget A: $67.5\nGrand total: $67.5\n"


def test_main_without_arguments():
    import subprocess
    import sys
    from pathlib import Path

    script = Path(__file__).with_name("orders_clean.py")

    result = subprocess.run(
        [sys.executable, str(script)],
        capture_output=True,
        text=True,
    )

    assert result.returncode != 0
    assert "Usage:" in result.stderr

def test_main_function_success(tmp_path, monkeypatch, capsys):
    import sys
    from orders_clean import main

    csv_file = tmp_path / "orders.csv"
    csv_file.write_text(
        "product,unit_price,quantity\nWidget A,5.00,15\n",
        encoding="utf-8",
    )

    monkeypatch.setattr(sys, "argv", ["orders_clean.py", str(csv_file)])

    main()

    captured = capsys.readouterr()
    assert captured.out == "Widget A: $67.5\nGrand total: $67.5\n"


def test_main_function_without_arguments(monkeypatch):
    import sys
    from orders_clean import main

    monkeypatch.setattr(sys, "argv", ["orders_clean.py"])

    with pytest.raises(SystemExit, match="Usage:"):
        main()

