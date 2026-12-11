# Funniest Error Message for Real Life Wins
#
# Writes a single sentence to /output/entry.txt: the funniest error message
# for an everyday human problem, realistic error code included.

import os

SENTENCE = (
    "Error 418: Human is a teapot — low on sleep, out of patience, "
    "pouring feelings instead of coffee since 6 a.m."
)


def main():
    sentence = " ".join(SENTENCE.split())
    assert "\n" not in sentence
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
