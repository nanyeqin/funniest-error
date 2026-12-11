# Funniest Error Message for Real Life Wins
#
# Writes a single sentence to /output/entry.txt: the funniest error message
# for an everyday human problem, realistic error code included.

import os

SENTENCE = (
    "Error 418: Human is a teapot — short on sleep, low on patience, "
    "currently pouring feelings instead of coffee."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
