"""2 A.M. Bank Text: One Liner

ALERT: Balance $3.14. Purchase: $64 candle named "Financial Stability." Ironic. I cannot afford irony.
"""

import os

ENTRY = 'ALERT: Balance $3.14. Purchase: $64 candle named "Financial Stability." Ironic. I cannot afford irony.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
