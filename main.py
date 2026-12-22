"""Write the dying phone's last line at 3% battery.

A farewell to the charger plus the one useful thing the last light
can still do, in a single sentence inside the 140-character gate.
"""

import os

LINE = (
    "Tell my charger I loved it; at 3% I'm burning my last light "
    "showing you it's in the other room."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
