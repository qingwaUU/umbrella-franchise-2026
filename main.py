import os

LINE = (
    "2026, reviewed honestly: I bought a sleep tracker to fix my rest, "
    "and it wakes me nightly at 3:14 a.m. to report I'm failing at being unconscious."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
