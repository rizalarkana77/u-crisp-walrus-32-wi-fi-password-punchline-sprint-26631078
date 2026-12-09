import os
from pathlib import Path

JOKE = "Dad set the Wi-Fi password to 'askyourmother'; Mum reset it to 'askyourfather'. Our router now hosts the world's smallest custody battle."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
