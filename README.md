# Order Reports

A Python command-line tool that reads online-store orders from a text file and prints a sales report.

## Features

- Loads orders from a plain text file
- Skips malformed lines instead of crashing and reports how many were skipped
- Calculates total revenue from paid orders
- Counts orders by status
- Finds the customer who spent the most
- Shows the top N most expensive orders

## Project Structure

```text
order-reports/
├── main.py      # entry point: loads orders and prints the report
├── models.py    # Order data model (dataclass)
├── parser.py    # parses text lines into Order objects
├── reports.py   # report functions: revenue, statuses, top customer, top orders
└── orders.txt   # sample input data
```

## Input Format

Each line in `orders.txt` describes one order:

```text
id;customer;product;price;quantity;status
```

Example:

```text
1;Olha;Laptop;25000;1;paid
```

Lines that do not have exactly 6 fields are skipped.

## Requirements

- Python 3.10+

No external libraries are needed.

## Usage

```bash
python3 main.py
```

## Example Output

```text
Loaded 5 orders, skipped 1

Revenue: 52400 UAH

Orders by status:
  paid: 3
  new: 1
  cancelled: 1

Top customer: Olha (27400 UAH)

Top 3 orders:
  #1 Olha: Laptop x1 = 25000 UAH
  #5 Ivan: Laptop x1 = 25000 UAH
  #4 Petro: Monitor x1 = 7000 UAH
```

## Skills Practiced

- Object-oriented programming with `dataclass`
- Type hints (`list[Order]`, `dict[str, int]`, `Order | None`)
- Splitting a project into modules
- File handling and text parsing
- Data aggregation with dictionaries, `sorted`, `max` and `lambda`

## Roadmap

- [ ] REST API with FastAPI
- [ ] Store orders in a database
- [ ] Unit tests with pytest
- [ ] Export reports to JSON