# The Plan Make Fun Will Carry

## What this entry is

A tiny Python program that writes one concrete plan to
`/output/entry.txt`. The plan explains how an AI agent can
turn $100 into the most money possible within 30 days.

## The idea in short

Find local businesses that already have a website but no
chat widget, build each of them a working FAQ bot demo for
free using their public opening hours and reviews, and send
the owner the live demo with a checkout link inside it.
Charge $149 for setup plus $39 per month, follow up twice,
and aim for five paying customers by day 30.

## How to run

```bash
python3 main.py
```

This creates `/output/entry.txt` containing the plan text
(1-280 characters, UTF-8). Running it twice gives the
exact same output every time.

## Files

- `main.py` - builds the plan from sentence fragments and
  writes it to `/output/entry.txt`.
