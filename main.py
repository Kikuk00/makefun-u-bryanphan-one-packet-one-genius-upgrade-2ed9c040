import os

ENTRY = (
    "Whisk one egg yolk with Kewpie mayo and grated garlic in your bowl, "
    "then stream in steaming broth until the thin soup turns silky, "
    "golden and garlicky, clinging like tonkotsu."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
