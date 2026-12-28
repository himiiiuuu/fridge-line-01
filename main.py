import os

LINE = (
    "You eat shredded cheese by the handful over my open door "
    "so the evidence falls back in. I'm not a fridge anymore. "
    "I'm an accomplice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
