#!/usr/bin/env python3
"""Write a single headline for crypto's last day."""

import os


# The joke lands because the denial stays calm while the price does not.
HEADLINE = "Crypto Falls to Zero; Holders Call It a Healthy Correction to the Original Price"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as output_file:
        output_file.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
