from pathlib import Path

from PIL import Image


SOURCE = Path("cherryx.png")
TARGET = Path("cherryx.ico")
SIZES = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]


def main() -> None:
    if not SOURCE.exists():
        raise FileNotFoundError(f"Missing source image: {SOURCE}")

    with Image.open(SOURCE) as image:
        image = image.convert("RGBA")
        image.save(TARGET, format="ICO", sizes=SIZES)

    print(f"Created {TARGET.resolve()}")


if __name__ == "__main__":
    main()
