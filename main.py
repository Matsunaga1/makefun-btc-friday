"""Bitcoin next Friday: one number, one reason."""

call = {
    "price": "$97,400",
    "when": "next Friday",
    "reason": (
        "ETF desks rebalance into year-end while thin holiday books "
        "turn steady spot bids into a slow squeeze, not a spike."
    ),
}

line = f"{call['price']} {call['when']}: {call['reason']}"

with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line)
