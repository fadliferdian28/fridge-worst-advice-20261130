#!/usr/bin/env python3
"""Your Fridge's Worst Advice — one line of terrible advice from a fridge."""
import os

LINE = "Freeze the leftovers, thaw them, freeze them again \u2014 germs hate cardio."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
