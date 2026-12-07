# Late-for-work excuse entry: the speaker was best man at their cat's wedding.
import os

ENTRY = "Sorry I'm late, I was best man at my cat's wedding and you can't just walk out during the vows."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
