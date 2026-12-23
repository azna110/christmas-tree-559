import os

LINE = (
    "I've held a crooked star, Grandma's glass angel and 214 lights since "
    "December 1st on one unrefilled bowl of water — so scream at "
    "6 a.m., kids; I pulled the all-nighter, and I'm a plant."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
