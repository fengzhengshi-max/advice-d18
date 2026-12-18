import os

LINE = (
    "Dad said 'if it's not bleeding, it's fine,' so I walked on a broken "
    "ankle for six days; it now forecasts rain better than my phone."
)


def main():
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
