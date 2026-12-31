#!/usr/bin/env python3
"""Estimate what can be reclaimed on a list of dividends, and the last day to file.

    python estimate.py --residence NL dividends.csv
    python estimate.py --residence US --today 2027-01-15 - < dividends.csv

The CSV has a header row with: date (YYYY-MM-DD, the payment date), country (two
letters: the country that withheld the tax), gross, withheld, currency.
Amounts use a point for decimals and no thousands separator.

reclaimable = withheld - gross x the rate that country may keep, never below zero.
Rates and periods come from rules.json beside this script. Nothing is sent or stored.
"""

import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

RULES = json.loads((Path(__file__).parent / "rules.json").read_text())
CENT = Decimal("0.01")


def last_day(rule: dict, paid: date) -> date:
    if rule["from"] == "end of payment year":
        month, day = map(int, rule.get("last_day", "12-31").split("-"))
        return date(paid.year + rule["years"], month, day)
    try:
        return paid.replace(year=paid.year + rule["years"])
    except ValueError:  # 29 February
        return paid.replace(year=paid.year + rule["years"], day=28)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", help="CSV file, or - for standard input")
    parser.add_argument("--residence", required=True, type=str.upper, choices=sorted(RULES))
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    options = parser.parse_args()
    rules = RULES[options.residence]
    source = sys.stdin if options.file == "-" else open(options.file, newline="", encoding="utf-8-sig")
    rows = csv.DictReader(source)
    wanted = {"date", "country", "gross", "withheld", "currency"}
    missing = wanted - {(name or "").strip().lower() for name in rows.fieldnames or []}
    if missing:
        print("Missing columns: " + ", ".join(sorted(missing)), file=sys.stderr)
        return 2

    totals: dict[str, Decimal] = defaultdict(Decimal)
    print("line | paid | country | gross | withheld | rate withheld | may keep | reclaimable | last day to file | remark")
    for number, raw in enumerate(rows, 2):
        row = {(key or "").strip().lower(): (value or "").strip() for key, value in raw.items() if not isinstance(value, list)}
        try:
            paid, gross, withheld = date.fromisoformat(row["date"]), Decimal(row["gross"]), Decimal(row["withheld"])
            if not (gross > 0 and 0 <= withheld <= gross):
                raise ValueError
        except (ValueError, InvalidOperation):
            print(f"{number} | not read: check the date and the amounts")
            continue
        country, currency = row["country"].upper(), row["currency"].upper()
        rate = withheld / gross
        rule = rules.get(country)
        if rule is None or rule.get("no_treaty"):
            why = "own country, not a foreign tax" if country == options.residence else "country not covered"
            if rule is not None:
                why = f"no tax treaty with this country since {rule['since']}: nothing to reclaim under a treaty"
            print(f"{number} | {paid} | {country} | {gross} | {withheld} {currency} | {rate:.2%} | - | - | - | {why}")
            continue
        amount = max(withheld - gross * Decimal(rule["keeps"]), Decimal(0)).quantize(CENT, rounding=ROUND_HALF_UP)
        until = last_day(rule, paid)
        remarks = []
        if paid > options.today:
            remarks.append("payment date is in the future")
        if amount == 0:
            remarks.append("nothing to reclaim")
        elif until < options.today:
            remarks.append("too late")
        else:
            if rate <= Decimal(rule["highest"]) + Decimal("0.005"):
                totals[currency] += amount
            if (until - options.today).days <= 92:
                remarks.append("less than three months left")
        if rate > Decimal(rule["highest"]) + Decimal("0.005"):
            remarks.append("more withheld than this country takes, so left out of the total: check the figures, or whether home-country tax is included")
        print(f"{number} | {paid} | {country} | {gross} | {withheld} {currency} | {rate:.2%} | {Decimal(rule['keeps']):.2%} | {amount} {currency} | {until} | {'; '.join(remarks) or '-'}")
    print()
    for currency, total in sorted(totals.items()):
        print(f"Still reclaimable, estimate: {total} {currency}")
    if not totals:
        print("Nothing in this list can still be reclaimed.")
    print("Counted for shares in the investor's own account. Retirement accounts differ: an IRA may get all Swiss tax back.")
    print("Estimate only. The country file in references/ has the conditions.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
