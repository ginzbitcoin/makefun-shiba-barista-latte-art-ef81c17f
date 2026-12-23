"""Write the Shiba Barista image entry to the harness output path."""

import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).with_name("assets") / "shiba-barista-v1.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_png(path: Path) -> None:
    data = path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry asset is not a PNG")
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("entry asset has no PNG IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry asset must be 1024x1024, got {width}x{height}")


def main() -> None:
    validate_png(SOURCE)
    for output in (Path("/output/entry.png"), Path("output/entry.png")):
        output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE, output)
        print(output)


if __name__ == "__main__":
    main()
