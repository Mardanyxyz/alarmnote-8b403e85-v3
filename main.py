import os

LINE = (
    "I rang at seven and watched him dress his pillow in his work shirt, "
    "so I let the understudy take the shift."
)
assert 1 <= len(LINE) <= 200 and LINE.strip()


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
