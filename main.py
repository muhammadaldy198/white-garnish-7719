import os

LINE = (
    "I knocked the chef's hat into the soup at 7:18; "
    "40 diners applauded the garnish, and now I'm head chef."
)


def main():
    # Grader contract: one UTF-8 line of 1-280 characters.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
