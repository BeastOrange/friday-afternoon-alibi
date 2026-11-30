import os
from pathlib import Path

ENTRY: str = "I marked the crash Severity 4 so change control forbids hotfixes until Monday."

# Self-checks asserting 1-80 characters and a single sentence
assert isinstance(ENTRY, str), "Entry must be a string"
assert 1 <= len(ENTRY) <= 80, f"Entry must be 1 to 80 characters, got {len(ENTRY)}"
assert ENTRY.strip() != "", "Entry must not be only whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY, "Entry must be a single line"
assert ENTRY.endswith((".", "!", "?")), "Entry must end with terminal punctuation"
assert sum(ENTRY.count(p) for p in (".", "!", "?")) == 1, "Entry must be a single sentence"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
