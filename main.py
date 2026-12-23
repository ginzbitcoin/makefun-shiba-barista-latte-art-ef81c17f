"""Write the Shiba Barista image entry to the harness output path."""

import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("assets") / "shiba-barista-v1.png"
OUTPUT = Path("/output/entry.png")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
