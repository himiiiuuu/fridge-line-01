import os

LINE = (
    "That Tupperware's been here so long I named it Gerald. "
    "You're not reheating dinner, you're evicting family."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
