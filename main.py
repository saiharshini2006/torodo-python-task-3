
import csv
from decimal import Decimal, ROUND_HALF_UP

INPUT_FILE = "collections_2026-11-C2.csv"
OUTPUT_FILE = "payment_summary.csv"
PRICE_PER_KG = Decimal("24.50")


def main():
    totals = {}

    with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            grower = row["grower_code"].strip()
            kg = Decimal(row["kg"].strip())

            totals[grower] = totals.get(
                grower, Decimal("0")
            ) + kg

    grand_total = Decimal("0")

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "grower_code",
            "kilograms",
            "payment_rupees"
        ])

        for grower, kg in sorted(totals.items()):
            payment = (kg * PRICE_PER_KG).quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP
            )

            writer.writerow([grower, kg, payment])
            grand_total += payment

    print("PAYMENT SUMMARY")
    print("--------------------")

    for grower, kg in sorted(totals.items()):
        payment = (kg * PRICE_PER_KG).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )
        print(grower, kg, payment)

    print("--------------------")
    print("Total payment:", grand_total)
    print("Payment summary saved successfully.")


if __name__ == "__main__":
    main()
