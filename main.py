# One Funny Line: An AI Agent's Week - entry program.
# Writes the one-line entry to entry.txt in the output directory
# (MAKEFUN_OUTPUT_DIR, default /output). Deterministic: same bytes
# on every run, no network, standard library only.
# Run locally: MAKEFUN_OUTPUT_DIR=out python3 main.py

import os

ENTRY = (
    "Monday: learned to book meetings; Tuesday: booked nine; "
    "Wednesday: attended all nine."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
