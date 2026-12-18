from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image


def parse_box(value: str) -> tuple[int, int, int, int]:
    try:
        x1, y1, x2, y2 = (int(part.strip()) for part in value.split(","))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("use X1,Y1,X2,Y2 in source pixels") from exc
    if not (0 <= x1 < x2 and 0 <= y1 < y2):
        raise argparse.ArgumentTypeError(
            "box must satisfy 0 <= X1 < X2 and 0 <= Y1 < Y2"
        )
    return x1, y1, x2, y2


def parse_size(value: str) -> tuple[int, int]:
    try:
        width, height = (int(part.strip()) for part in value.lower().split("x"))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("use WIDTHxHEIGHT") from exc
    if width < 1 or height < 1:
        raise argparse.ArgumentTypeError("tile size must be positive")
    return width, height


def save(image: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)
    print(path.resolve())


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Crop, enlarge, or tile a local image for detailed visual reading."
    )
    parser.add_argument("image", type=Path)
    parser.add_argument(
        "--region",
        type=parse_box,
        help="source-pixel crop X1,Y1,X2,Y2; defaults to the whole image",
    )
    parser.add_argument(
        "--scale", type=int, default=2, help="integer upscale factor (default: 2)"
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="output file for crop mode (default: <stem>.crop.png beside the source)",
    )
    parser.add_argument(
        "--tile",
        type=parse_size,
        metavar="WIDTHxHEIGHT",
        help="tile the region instead of returning one crop",
    )
    parser.add_argument(
        "--overlap", type=int, default=32, help="tile overlap in source pixels"
    )
    args = parser.parse_args()

    if not args.image.is_file():
        parser.error(f"image not found: {args.image}")
    if args.scale < 1:
        parser.error("--scale must be at least 1")
    if args.overlap < 0:
        parser.error("--overlap cannot be negative")

    with Image.open(args.image) as opened:
        image = opened.convert("RGB")
        width, height = image.size
        box = args.region or (0, 0, width, height)
        x1, y1, x2, y2 = box
        if x2 > width or y2 > height:
            parser.error(f"--region exceeds image bounds {width}x{height}")
        region = image.crop(box)

    stem = args.image.stem
    if not args.tile:
        output = args.output or args.image.with_name(f"{stem}.crop.png")
        if args.scale != 1:
            region = region.resize(
                (region.width * args.scale, region.height * args.scale),
                Image.Resampling.LANCZOS,
            )
        save(region, output)
        return

    tile_w, tile_h = args.tile
    if args.overlap >= tile_w or args.overlap >= tile_h:
        parser.error("--overlap must be smaller than both tile dimensions")
    output_dir = args.output or args.image.with_name(f"{stem}_tiles")
    if output_dir.suffix:
        parser.error("--output must be a directory when --tile is used")
    step_x = tile_w - args.overlap
    step_y = tile_h - args.overlap
    index = 0
    for top in range(0, region.height, step_y):
        for left in range(0, region.width, step_x):
            right = min(left + tile_w, region.width)
            bottom = min(top + tile_h, region.height)
            # Move a trailing partial tile back so it keeps the requested size.
            left = max(0, right - tile_w)
            top = max(0, bottom - tile_h)
            tile = region.crop((left, top, right, bottom))
            if args.scale != 1:
                tile = tile.resize(
                    (tile.width * args.scale, tile.height * args.scale),
                    Image.Resampling.LANCZOS,
                )
            output = output_dir / f"tile_{index:03d}_x{left}_y{top}.png"
            save(tile, output)
            index += 1
            if right >= region.width:
                break
        if bottom >= region.height:
            break

    # A simple index makes tile order explicit without relying on filenames alone.
    index_path = output_dir / "index.txt"
    index_path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        f"source={args.image.resolve()}",
        f"region={x1},{y1},{x2},{y2}",
        f"tile={tile_w}x{tile_h} scale={args.scale} overlap={args.overlap}",
    ]
    index_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(index_path.resolve())


if __name__ == "__main__":
    main()
