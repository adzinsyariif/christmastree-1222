import os

LINE = (
    "Since December 1st I've held Grandma's glass bird, the lights and a "
    "crooked star while the cat climbed me and my bowl stayed dry; at "
    "6 a.m. you thank Santa — apparently I'm just the furniture."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
