"""Entry for 'One Line: The Funniest Excuse for Calling in Sick'.

Validates the 113-character excuse line against the 1-160 character
gate (including a guard rejecting double spaces and tab characters),
then writes it plus exactly one trailing newline to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt when
the variable is unset or empty. Standard library only.
"""
import os
import pathlib

LINE = (
    "I sneezed at 6:40 so hard my smartwatch asked if I'd been in "
    "a car crash and offered to call an ambulance for me."
)


def validate(line: str) -> None:
    """Enforce the bounty gate explicitly before anything is written."""
    if not line.strip():
        raise ValueError("entry line must be non-empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if "\t" in line:
        raise ValueError("entry must not contain tab characters")
    if any(ord(c) < 32 for c in line):
        raise ValueError("entry must not contain control characters")
    if any(ord(c) in (0x2028, 0x2029, 0x0085) for c in line):
        raise ValueError("entry must not contain unicode line separators")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII so judges render it verbatim")
    if not 1 <= len(line) <= 160:
        raise ValueError(
            f"entry length {len(line)} is outside the 1-160 character gate"
        )


def main() -> None:
    validate(LINE)
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = pathlib.Path(raw_dir) if raw_dir else pathlib.Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Render guard: the file is the line plus exactly one final newline,
    # never leading/trailing spaces a judge might trim differently.
    rendered = LINE.strip() + "\n"
    if rendered.count("\n") != 1 or len(rendered) - 1 != len(LINE):
        raise ValueError("rendered entry must be the line plus one newline")
    (out_dir / "entry.txt").write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
