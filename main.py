"""Wi-Fi Password Punchline Sprint entry.

Writes a single 137-character joke to ``entry.txt`` in the output
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
The joke is assembled from its setup, turn, and punchline so each
beat can be reviewed on its own without changing the final text.
"""

import os
from pathlib import Path

EXPECTED_LENGTH = 137

SETUP = "Dad set the Wi-Fi password to 'askyourmother'; "
TURN = "Mum reset it to 'askyourfather'. "
PUNCHLINE = "Our router now hosts the world's smallest custody battle."
JOKE = SETUP + TURN + PUNCHLINE


def write_entry(output_dir: Path) -> Path:
    """Write the joke verbatim (no trailing newline) and return its path."""
    if len(JOKE) != EXPECTED_LENGTH:
        raise ValueError(f"joke must be {EXPECTED_LENGTH} chars, got {len(JOKE)}")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(JOKE, encoding="utf-8")
    return entry_path


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir)


if __name__ == "__main__":
    main()
