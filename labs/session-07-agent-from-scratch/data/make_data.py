"""Generate the synthetic Acme Outdoor weekly sales dataset used in the lab.

Acme Outdoor is a fictional retailer. The numbers are random but seeded, so
everyone gets the same file. One store (S04) is built to underperform in the
second half of the quarter, so the agent has something real to investigate.

Run:  python data/make_data.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

RNG = np.random.default_rng(seed=7)

STORES = [
    ("S01", "Austin", "South"),
    ("S02", "Nashville", "South"),
    ("S03", "Atlanta", "Southeast"),
    ("S04", "Charlotte", "Southeast"),
    ("S05", "Denver", "Mountain"),
    ("S06", "Boulder", "Mountain"),
]
CATEGORIES = {"Footwear": 120.0, "Apparel": 65.0, "Camping": 180.0, "Accessories": 25.0}
WEEKS = range(1, 13)


def build() -> pd.DataFrame:
    rows = []
    for store_id, city, region in STORES:
        store_scale = RNG.uniform(0.8, 1.2)
        for week in WEEKS:
            for category, price in CATEGORIES.items():
                base_units = RNG.normal(220, 25) * store_scale
                return_rate = RNG.uniform(0.03, 0.07)
                if store_id == "S04" and week >= 7:
                    # A stockout in Camping and a quality issue in Footwear.
                    base_units *= 0.55 if category == "Camping" else 0.85
                    if category == "Footwear":
                        return_rate = RNG.uniform(0.14, 0.20)
                units = max(int(base_units), 0)
                revenue = round(units * price * RNG.uniform(0.95, 1.05), 2)
                returns = int(units * return_rate)
                rows.append(
                    {
                        "store_id": store_id,
                        "city": city,
                        "region": region,
                        "week": week,
                        "category": category,
                        "units": units,
                        "revenue": revenue,
                        "returns": returns,
                    }
                )
    return pd.DataFrame(rows)


if __name__ == "__main__":
    out = Path(__file__).parent / "acme_sales.csv"
    df = build()
    df.to_csv(out, index=False)
    print(f"Wrote {len(df)} rows to {out}")
