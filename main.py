"""The Funniest Gym Excuse - writes one line to /output/entry.txt."""

import os

LINE = "My trainer texted 'leg day' and my knees replied 'new phone, who dis?'"
# Duel winner (10-0): shortest, most specific, payoff lands on the last words.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
