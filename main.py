"""Write the honest deadline excuse to entry.txt."""

import os

TEXT = (
    "Sorry — I spent Tuesday 'just checking one thing,' Wednesday recovering from Tuesday, "
    "and Thursday discovering the deadline was real. It's done now; my time management is still in beta."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
