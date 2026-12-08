"""One bold line for 2027: crypto and AI converge when an autonomous agent
raises tokenized equity to buy stranded energy capacity for its own compute,
so the grid's customer stops being a company and becomes a wallet address."""

import os

ENTRY = "By October 2027, an AI agent buys a mothballed gas plant with tokenized equity to power its own inference, and the grid starts sending bills to a wallet address instead of a company."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
