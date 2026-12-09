"""Wi-Fi Password Punchline Sprint entry.

Writes one original one-liner about Wi-Fi passwords to /output/entry.txt.
"""

import os

JOKE = "I picked a Wi-Fi password nobody could guess, then taped it under the router so everyone could read it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
