#!/usr/bin/env python3
"""Manually copy a predefined current directory into one archive snapshot."""

import argparse
import hashlib
import csv
from urllib.parse import quote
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


def rebase_report_links(stage: Path, current: Path, archive: Path, root: Path) -> None:
    """Keep archived report links within its own snapshot and reconcile integrity metadata."""
    report = stage / f"{current.parent.name}_report.md"
    if not report.is_file():
        return
    before = report.read_text(encoding="utf-8")
    current_prefix = quote(current.relative_to(root).as_posix() + "/", safe="/")
    archive_prefix = quote(archive.relative_to(root).as_posix() + "/", safe="/")
    after = before.replace("](" + current_prefix, "](" + archive_prefix)
    if before == after:
        return
    # This branch applies only to notebook output snapshots with schema-aware manifests.
    import pyarrow as pa
    import pyarrow.parquet as pq

    stem = stage / "artifacts/artifact_manifest"
    table = pq.read_table(stem.with_suffix(".parquet"))
    rows = table.to_pylist()
    with stem.with_suffix(".csv").open(encoding="utf-8", newline="") as stream:
        csv_rows = list(csv.DictReader(stream, delimiter=";"))
    if [{key: str(value) for key, value in row.items()} for row in rows] != csv_rows:
        raise ValueError("Artifact manifest CSV/Parquet mismatch before report rebasing")
    matches = [row for row in rows if row["FILE"] == report.name]
    if len(matches) != 1:
        raise ValueError("Artifact manifest must identify exactly one phase report")
    for row in rows:
        relative = Path(row["FILE"])
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Invalid artifact path in report manifest")
        payload = stage / relative
        if payload.stat().st_size != row["BYTES"] or hashlib.sha256(payload.read_bytes()).hexdigest() != row["SHA256"]:
            raise ValueError("Artifact integrity check failed before report rebasing")
    report.write_text(after, encoding="utf-8")
    matches[0].update(BYTES=report.stat().st_size, SHA256=hashlib.sha256(report.read_bytes()).hexdigest())
    updated = pa.Table.from_pylist(rows, schema=table.schema)
    pq.write_table(updated, stem.with_suffix(".parquet"))
    with stem.with_suffix(".csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=table.column_names, delimiter=";", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with stem.with_suffix(".csv").open(encoding="utf-8", newline="") as stream:
        verified_csv = list(csv.DictReader(stream, delimiter=";"))
    if (not pq.read_table(stem.with_suffix(".parquet")).equals(updated)
            or verified_csv != [{key: str(value) for key, value in row.items()} for row in rows]):
        raise ValueError("Artifact manifest changed during report rebasing")


def archive_snapshot(parent: Path, *, overwrite: bool = False, repository_root: Path | None = None) -> Path:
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
        if repository_root is not None:
            rebase_report_links(stage, current, archive, repository_root)
            if tree_signature(current) != before:
                raise ValueError("Current source changed while preparing archived links")
        publish_directory(stage, archive)
    return archive


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True,
                        choices=("phase1-outputs", "phase1-evidence", "phase2-outputs", "phase2-quality",
                                 "phase3-outputs", "phase3-evidence", "phase4-outputs", "phase4-taxonomy",
                                 "phase5-outputs", "phase5-classification"),
                        help="Select the current directory to copy; arbitrary paths are not accepted")
    parser.add_argument("--prd", action="store_true", help="Use production paths instead of example paths")
    parser.add_argument("--overwrite", action="store_true", help="Replace the existing archive snapshot")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    parents = {
        "phase1-outputs": root / "outputs" / (".exports" if args.prd else "exports") / "phase1",
        "phase1-evidence": root / "data" / ("data-prd" if args.prd else "data-example") / "interim/phase1_evidence",
        "phase2-outputs": root / "outputs" / (".exports" if args.prd else "exports") / "phase2",
        "phase2-quality": root / "data" / ("data-prd" if args.prd else "data-example") / "processed/phase2_quality",
        "phase3-outputs": root / "outputs" / (".exports" if args.prd else "exports") / "phase3",
        "phase3-evidence": root / "data" / ("data-prd" if args.prd else "data-example") / "processed/phase3_evidence",
        "phase4-outputs": root / "outputs" / (".exports" if args.prd else "exports") / "phase4",
        "phase4-taxonomy": root / "data" / ("data-prd" if args.prd else "data-example") / "processed/phase4_taxonomy",
        "phase5-outputs": root / "outputs" / (".exports" if args.prd else "exports") / "phase5",
        "phase5-classification": root / "data" / ("data-prd" if args.prd else "data-example") / "processed/phase5_classification",
    }
    try:
        destination = archive_snapshot(parents[args.target], overwrite=args.overwrite,
                                       repository_root=root if args.target.endswith("-outputs") else None)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Snapshot not saved: {exc}\n")
    print(f"Snapshot saved: {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
