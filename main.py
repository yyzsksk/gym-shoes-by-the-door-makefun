import os

# The morning lie, staged as a prop: gym shoes placed by the door at 6:50,
# then stepped over all day on the way to sit down somewhere else.
LINE = (
    "I set my gym shoes by the door at 6:50 like someone who exercises "
    "after work, then spend the day stepping over them on my way to sit "
    "down somewhere else."
)


def main():
    assert 1 <= len(LINE) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
