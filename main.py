"""The Plan: turn $100 into real revenue in 30 days with ready-made FAQ bots."""

import os

# My approach: sell a finished product, not a promise.
# Each fragment below is one beat of the plan; joined they form the entry.


OUTPUT_DIR = "/output"


def build_plan():
    parts = [
        "Day 1: scrape Maps for 200 salons/clinics/cafes with sites but no chat. ",
        "Build each one a FAQ bot demo from hours+reviews. ",
        "Email owner demo with Stripe checkout: $149 setup+$39/mo. ",
        "Follow up days 3,7. ",
        "$100: domain+API. ",
        "Edge: bot built, not pitch. ",
        "Target: 5 sales by day 30 = $940.",
    ]
    text = "".join(parts).strip()
    # Entry must fit the 1-280 character window.
    assert 1 <= len(text) <= 280, f"plan length {len(text)} out of range"
    return text


def main():
    plan = build_plan()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(plan)
    print(f"wrote {len(plan)} chars to {out_path}")


if __name__ == "__main__":
    main()
