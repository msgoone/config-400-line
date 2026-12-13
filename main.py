import os

LINE = (
    "In my 400-line config, line 387 sets greeting='hello world'; "
    "the other 399 are load-bearing fear — delete one and I must explain why I wrote it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
