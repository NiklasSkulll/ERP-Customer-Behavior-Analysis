#!/usr/bin/env python3
"""Manually copy a predefined current directory into one archive snapshot."""

import argparse
import hashlib
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import uuid


def reject_symlink_path(path: Path) -> None:
    for part in (path, *path.parents):
        if part.is_symlink():
            raise ValueError(f"Symlink paths are not supported: {part}")


def tree_signature(directory: Path) -> dict[str, str | None]:
    """Record relative directories and file hashes without following symlinks."""
    reject_symlink_path(directory)
    if not directory.is_dir():
        raise ValueError(f"Expected a directory: {directory}")
    signature = {}

    def visit(folder: Path) -> None:
        for path in sorted(folder.iterdir()):
            key = path.relative_to(directory).as_posix()
            if path.is_symlink():
                raise ValueError(f"Symlinks are not supported: {path}")
            if path.is_dir():
                signature[key + "/"] = None
                visit(path)
            elif path.is_file():
                with path.open("rb") as stream:
                    signature[key] = hashlib.file_digest(stream, "sha256").hexdigest()
            else:
                raise ValueError(f"Special files are not supported: {path}")

    visit(directory)
    return signature


def publish_directory(stage: Path, destination: Path) -> None:
    """Replace a directory, restoring its predecessor if publication fails."""
    reject_symlink_path(destination)
    if destination.exists() and not destination.is_dir():
        raise ValueError(f"Destination is not a directory: {destination}")
    backup = destination.with_name(f".{destination.name}-previous-{uuid.uuid4().hex}")
    had_previous = destination.exists()
    if had_previous:
        destination.replace(backup)
    try:
        stage.replace(destination)
    except BaseException:
        if had_previous:
            # Backup is outside temporary staging so a failed restoration preserves it.
            backup.replace(destination)
        raise
    if had_previous:
        shutil.rmtree(backup)


def archive_snapshot(parent: Path, *, overwrite: bool = False) -> Path:
    parent = Path(parent)
    current, archive = parent / "current", parent / "archive"
    reject_symlink_path(archive)
    before = tree_signature(current)
    if not any(value is not None for value in before.values()):
        raise ValueError(f"Current snapshot contains no files: {current}")
    if archive.exists():
        if not overwrite:
            raise FileExistsError(f"Archive already exists: {archive}; use --overwrite to replace it")
        tree_signature(archive)
    with TemporaryDirectory(prefix=".archive-copy-", dir=parent) as temporary:
        stage = Path(temporary) / "snapshot"
        shutil.copytree(current, stage, symlinks=True)
        if tree_signature(stage) != before or tree_signature(current) != before:
            raise ValueError("Snapshot verification failed: copied content or current source changed")
        publish_directory(stage, archive)
    return archive


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, choices=("phase1-outputs", "phase1-evidence"),
                        help="Select the current directory to copy; arbitrary paths are not accepted")
    parser.add_argument("--prd", action="store_true", help="Use production paths instead of example paths")
    parser.add_argument("--overwrite", action="store_true", help="Replace the existing archive snapshot")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    parents = {
        "phase1-outputs": root / "outputs" / (".exports" if args.prd else "exports") / "phase1",
        "phase1-evidence": root / "data" / ("data-prd" if args.prd else "data-example") / "interim/phase1_evidence",
    }
    try:
        destination = archive_snapshot(parents[args.target], overwrite=args.overwrite)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Snapshot not saved: {exc}\n")
    print(f"Snapshot saved: {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
