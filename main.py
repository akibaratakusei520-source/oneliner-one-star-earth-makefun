"""One-Star Reviews of Planet Earth — a one-line entry for make.fun.

One star. Great views, terrible landlord: rent is due every month, the
weather has no customer service, and the Wi-Fi in the mountains is
a rumor.
"""

import os
from pathlib import Path

LINE = "One star. Great views, terrible landlord. Rent is due every month, the weather has no customer service, and the Wi-Fi in the mountains is a rumor."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
