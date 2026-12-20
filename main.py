import os

ENTRY = (
    "Whisk one egg yolk, a spoon of Kewpie mayo and grated garlic in your "
    "bowl, then stream in hot broth until it turns silky, golden and "
    "garlicky, clinging to noodles like tonkotsu."
)

# Gate guard: one sentence, at most 180 characters.
assert len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 180"
assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "entry must be one sentence"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
