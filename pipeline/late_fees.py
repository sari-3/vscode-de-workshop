"""Late fees per customer for August 2022.

Reads data/rentals_2022_08.csv (an extract of Pagila's rental table) and
works out how much each customer owes in late fees.

A rental is late when it is kept for more whole days than the film's
rental_duration. Each day over costs LATE_FEE_PER_DAY.

Run it from the repository folder:

    python pipeline/late_fees.py
"""

import csv
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "rentals_2022_08.csv"
LATE_FEE_PER_DAY = 1.00  # pounds per day late, as agreed with the store managers
LATE_FEE_PER_DAY = 1.50

def read_rentals(path):
    """Return the rows of the CSV file as a list of dictionaries."""
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def days_late(rental):
    """Number of whole days a rental was kept beyond its rental_duration."""
    rented = datetime.fromisoformat(rental["rental_date"])
    try:
        rental_duration = float(rental["rental_duration"])
    except (TypeError, ValueError):
        raise ValueError("rental_duration must be a whole number") from None
    if not duration.is_integer():
        raise ValueError("rental_duration must be a whole number")
    if not rental["return_date"]:
        return 0
    returned = datetime.fromisoformat(rental["return_date"])
    days_kept = (returned - rented).days
    return max(days_kept - int(duration), 0)


def fees_by_customer(rentals):
    """Total late fee for each customer, keyed by customer name."""
    fees = {}
    for rental in rentals:
        fee = days_late(rental) * LATE_FEE_PER_DAY
        name = rental["customer_name"]
        fees[name] = fees.get(name, 0) + fee
    return fees


def main():
    rentals = read_rentals(DATA_FILE)
    fees = fees_by_customer(rentals)
    top_five = sorted(fees.items(), key=lambda item: item[1], reverse=True)[:5]

    print(f"{len(rentals)} rentals, total late fees £{sum(fees.values()):,.2f}")
    print("Top five customers by late fees:")
    for name, fee in top_five:
        print(f"  {name:<25} £{fee:,.2f}")


if __name__ == "__main__":
    main()
