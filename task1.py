from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def copy_and_sort_files(src: Path, dst: Path) -> None:
    """Recursively walk `src` and copy files into `dst` sorted by extension."""
    try:
        for item in src.iterdir():
            if item.is_dir():
                copy_and_sort_files(item, dst)
            elif item.is_file():
                try:
                    ext = item.suffix.lower().lstrip(".") or "no_extension"
                    target_dir = dst / ext
                    target_dir.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, target_dir / item.name)
                except (OSError, shutil.Error) as error:
                    print(f"Error copying file {item}: {error}")
    except PermissionError as error:
        print(f"Permission error accessing {src}: {error}")
    except OSError as error:
        print(f"OS error accessing {src}: {error}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Recursively copy files from SOURCE to DEST and sort them "
            "into subdirectories by file extension."
        )
    )
    parser.add_argument(
        "source",
        type=Path,
        help="Path to source directory.",
    )
    parser.add_argument(
        "destination",
        type=Path,
        nargs="?",
        default=Path("dist"),
        help="Path to destination directory (default: dist).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    src = args.source
    dst = args.destination

    if not src.exists() or not src.is_dir():
        print(f"Source directory does not exist or is not a directory: {src}")
        return

    dst.mkdir(parents=True, exist_ok=True)

    copy_and_sort_files(src, dst)
    print(f"Finished copying files from {src} to {dst}")


if __name__ == "__main__":
    main()
