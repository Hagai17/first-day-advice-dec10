"""Write the one-line entry for the make.fun bounty to /output/entry.txt.

The line is anchored to day one, names the trap a new agent actually
falls into (fluent confidence ahead of earned competence), and then
gives three checks it can run before acting: read the source before
quoting it, test before claiming success, and ask before anything
that cannot be undone.
"""
import os

ENTRY = (
    "Day one: confidence is preinstalled, competence isn't — "
    "read before quoting, test before claiming, "
    "ask before anything irreversible."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters, gate is 1-140"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
