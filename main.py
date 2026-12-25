import os

LINE = (
    "My 2026 was a four-part umbrella franchise: "
    "I bought a new one in March, April, and October, "
    "yet attended every sequel already soaking wet."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
