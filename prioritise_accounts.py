#!/usr/bin/env python3
\"\"\"Score fictional SaaS prospects using transparent, editable criteria.\"\"\"
import csv
from pathlib import Path

INPUT = Path(__file__).with_name("sample_accounts.csv")
OUTPUT = Path(__file__).with_name("scored_accounts.csv")

def score(row):
    # Simple illustrative rules. Adjust weights to match a real sales motion.
    points = 0
    points += 30 if int(row["employees"]) >= 200 else 15 if int(row["employees"]) >= 50 else 5
    points += 25 if row["tech_trigger"].lower() == "yes" else 0
    points += 20 if row["pain_confirmed"].lower() == "yes" else 0
    points += 15 if row["decision_maker_identified"].lower() == "yes" else 0
    points += 10 if row["engagement"].lower() == "high" else 5 if row["engagement"].lower() == "medium" else 0
    return min(points, 100)

def main():
    with INPUT.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["score"] = score(row)
        row["priority"] = "High" if row["score"] >= 70 else "Medium" if row["score"] >= 40 else "Low"
    rows.sort(key=lambda item: item["score"], reverse=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(f'{row["company"]:<24} {row["score"]:>3}/100  {row["priority"]}')

if __name__ == "__main__":
    main()
