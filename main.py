import os

UPGRADE = (
    "Bloom chili crisp and garlic in the packet oil, toss with the "
    "noodles, then crown with a jammy egg and torn nori - instant "
    "ramen, dressed like it pays rent downtown."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        assert len(UPGRADE) <= 180
        fh.write(UPGRADE.strip())


if __name__ == "__main__":
    main()
