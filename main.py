#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

The phone speaks its own farewell as the battery hits 1%:
no charger begging, just 47 open tabs, one alarm nobody will
wake up to, and a photo that was never deleted.

Writes the line to /output/entry.txt. Gate: UTF-8 text of
1 to 200 characters, not only white space.
"""

import os

ENTRY = "47 tabs open, one alarm you'll sleep through, and a photo of your ex I never deleted. I die as I lived: cluttered."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
