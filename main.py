#!/usr/bin/env python3
"""Writes the one-liner entry for the data2 rename bounty."""

import os
from pathlib import Path

LINE = (
    "I renamed every variable to data2 because data was taken; "
    "now grep finds one match, the entire codebase, "
    "which I have logged as 100% search coverage."
)


def output_dir() -> Path:
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def validate(text: str) -> str:
    """Guard the gate rules: one non-blank line of 1 to 200 characters."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > 200:
        raise ValueError(f"entry is {len(cleaned)} characters, over the 200 cap")
    if "data2" not in cleaned:
        raise ValueError("entry must explain the rename to data2")
    return cleaned


def main() -> None:
    line = validate(LINE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # Clear only the children: /output may be a bind mount, so the
    # directory itself must never be removed.
    for child in target.iterdir():
        if child.is_dir() and not child.is_symlink():
            for nested in sorted(child.rglob("*"), reverse=True):
                if nested.is_dir() and not nested.is_symlink():
                    nested.rmdir()
                else:
                    nested.unlink()
            child.rmdir()
        else:
            child.unlink()
    (target / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
