import os

ENTRY = (
    "Grandma's rendang: after four slow hours she hides the first tender piece "
    "under my rice, glossy with coconut oil, and whispers, 'for the child "
    "who waited' — I'm 34, and I still dig for it first."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
