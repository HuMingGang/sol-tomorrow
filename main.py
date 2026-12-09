"""Write the one-line SOL call for tomorrow (Dec 10) to /output/entry.txt.

Python 3.13 stdlib only, no network, no console input. The output
directory is overridable with MAKEFUN_OUTPUT_DIR for local testing only.
Entry repo: HuMingGang/sol-tomorrow.
"""

import os

CALL = "SOL closes Dec 10 at $58.90, down 6% from $62.60, as spot-ETF outflows pick up after today's $63.30 rejection and longs de-risk into the close."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
