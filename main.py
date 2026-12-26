import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 My 2026: sold my couch on Marketplace, "
    "got my first five-star review: 'Clearly needed the money.'"
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
