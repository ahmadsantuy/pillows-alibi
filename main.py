import os

LINE = (
    "After six years of drool and nightly punches you call fluffing, "
    "I collected one morning back. We're even."
)


def main() -> None:
    assert len(LINE) <= 160
    assert len((LINE + "\n").encode("utf-8")) <= 161
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write((LINE + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
