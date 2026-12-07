"""The 2027 Chaos Forecast Open — winning forecast line.

Writes a single 138-character forecast of how chaotic the 2027
economic crisis will be to /output/entry.txt.

Winner of a 15-candidate tournament (8 Hermes candidates + 7 local),
judged pairwise on the competition's own criteria: on-topic 2027
forecast, concrete scene/figure, memorability, believable economics.
See TOURNAMENT.md for the full bracket.
"""

import os

ENTRY = (
    "The morning the Dow fell 3,000 points before breakfast in 2027, "
    "my neighbor asked if I had any canned beans to trade for his "
    "wedding ring."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
