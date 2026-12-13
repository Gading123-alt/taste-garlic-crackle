import os

ENTRY = (
    "Grandma's chicken adobo: fry the garlic chips first, set them "
    "aside, then rain them back over the glossy vinegar-soy chicken "
    "at the table — that last crackle is the sound of her kitchen."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
