import os

TEXT = (
    "3pm. I'm empty, you've read the same email four times, and Priya "
    "just asked if you're still typing. Refill me before you reply-all."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
