# Santa's funniest excuse for the wrong gift (make.fun entry)
import os

line = "Look, I checked the list twice, not the gift tags."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
