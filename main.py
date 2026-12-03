"""One-liner entry: Drama Queen Houseplant.

The brief asks for a drama queen houseplant, in one line. This entry is spoken by the plant itself, in the first person, after one missed watering. The plant is not merely thirsty; it is auditioning for a tragedy. The complaint works because it contrasts the plant with the fern: the fern gets a mister, a device that sprays it gently, while the plant gets abandonment issues. The joke lands on the idea that the plant treats a single missed watering as a betrayal worthy of a stage play. A plant with a grievance and a sense of theatre is funnier than a plant that simply asks for water, and the fern is the rival.
"""
import os

LINE = "One missed watering and I'm auditioning for a tragedy. The fern gets a mister, I get abandonment issues."

assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} outside gate 1..140"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
