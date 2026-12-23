"""Compare a local release ZIP/TAR with a Git commit, requiring expanded LFS files.

No extraction, download, checkout, LFS-cache access or repository writes occur.
The reference commit must be available in the local repository. A single wrapper
directory, as used in GitHub/Zenodo source archives, is allowed.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import stat
import subprocess
import sys
import tarfile
import zipfile


PROTECTED = (
    "data/data-prd", "outputs/.exports", "src/.notebooks",
    "docs/.bachelor-thesis", "docs/literature/.literature-source-files",
    ".git", ".serena/cache", ".serena/logs", ".serena/project.local.yml",
)
POINTER = re.compile(
    rb"version https://git-lfs.github.com/spec/v1\n"
    rb"oid sha256:([a-f0-9]{64})\nsize ([0-9]+)\n"
)


def safe_name(name):
    """Reject noncanonical archive paths before opening any member."""
    name = name.rstrip("/")
    if (not name or name.startswith("/") or "\\" in name or ":" in name
            or any(part in ("", ".", "..") for part in name.split("/"))):
        raise ValueError(f"Unsafe archive/Git path: {name!r}")
    return name


def check_public(name):
    if (any(name == prefix or name.startswith(prefix + "/") for prefix in PROTECTED)
            or ".env" in name.split("/")):
        raise ValueError("A protected/private path is present in the release")


def digest_stream(stream, size):
    """Hash exactly size bytes, retaining only enough prefix to identify pointers."""
    digest = hashlib.sha256()
    prefix = bytearray()
    remaining = size
    while remaining:
        chunk = stream.read(min(remaining, 1024 * 1024))
        if not chunk:
            raise ValueError("Truncated file content")
        digest.update(chunk)
        prefix.extend(chunk[:max(0, 1024 - len(prefix))])
        remaining -= len(chunk)
    return digest.hexdigest(), bytes(prefix)


def git_output(repository, *args):
    result = subprocess.run(
        ["git", "-C", str(repository), *args], capture_output=True, check=False,
    )
    if result.returncode:
        raise ValueError("Git reference/object unavailable; fetch the release tag first")
    return result.stdout


def expected_files(repository, reference):
    """Use Git blobs and LFS pointer identities, never dirty working-tree files."""
    commit = git_output(
        repository, "rev-parse", "--verify", "--end-of-options", reference + "^{commit}",
    ).decode("ascii").strip()
    tree = git_output(repository, "ls-tree", "-r", "-z", "--full-tree", commit)
    entries = []
    for record in tree.split(b"\0"):
        if not record:
            continue
        metadata, raw_name = record.split(b"\t", 1)
        mode, kind, oid = metadata.split()
        name = safe_name(raw_name.decode("utf-8"))
        check_public(name)
        if kind != b"blob" or mode not in (b"100644", b"100755"):
            raise ValueError(f"Unsupported Git symlink/submodule/special entry: {name}")
        entries.append((name, oid))
    if not entries:
        raise ValueError("The reference has no regular files")
    expected = {}
    with subprocess.Popen(
        ["git", "-C", str(repository), "cat-file", "--batch"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ) as process:
        for name, oid in entries:
            process.stdin.write(oid + b"\n")
            process.stdin.flush()
            header = process.stdout.readline().split()
            if len(header) != 3 or header[0] != oid or header[1] != b"blob":
                raise ValueError(f"Git blob unavailable: {name}")
            size = int(header[2])
            digest, prefix = digest_stream(process.stdout, size)
            if process.stdout.read(1) != b"\n":
                raise ValueError("Invalid Git batch response")
            pointer = POINTER.fullmatch(prefix) if size <= 1024 else None
            if prefix.startswith(b"version https://git-lfs.github.com/spec/"):
                if pointer is None:
                    raise ValueError(f"Unsupported or malformed LFS pointer: {name}")
                digest, size = pointer[1].decode("ascii"), int(pointer[2])
            expected[name] = {"sha256": digest, "size": size, "lfs": pointer is not None}
        process.stdin.close()
        if process.wait():
            raise ValueError("Could not read the reference Git blobs")
    return commit, expected


def verify_members(expected, entries, open_member):
    """Validate the entire inventory before streaming any archive file."""
    names = [(safe_name(name), size, member, directory)
             for name, size, member, directory in entries]
    files = [entry for entry in names if not entry[3]]
    if not files:
        raise ValueError("The archive contains no regular files")
    prefix = ""
    if not all(name in expected for name, _, _, _ in files):
        candidate = files[0][0].split("/", 1)[0] + "/"
        if all(name.startswith(candidate) for name, _, _, _ in files):
            prefix = candidate
    normalized = {}
    directories = set()
    for name, size, member, directory in names:
        if directory and prefix and name == prefix[:-1]:
            continue
        name = name[len(prefix):] if prefix and name.startswith(prefix) else name
        check_public(name)
        if directory:
            directories.add(name)
            continue
        if name in normalized:
            raise ValueError(f"Duplicate archive file: {name}")
        normalized[name] = (size, member)
    for name in set(normalized) | directories:
        parts = name.split("/")
        if (name in normalized and name in directories
                or any("/".join(parts[:end]) in normalized
                       for end in range(1, len(parts)))):
            raise ValueError(f"Archive file/directory collision: {name}")
    missing = sorted(expected.keys() - normalized.keys())
    extra = sorted(normalized.keys() - expected.keys())
    if missing or extra:
        raise ValueError(f"Archive inventory differs: missing={missing[:10]}, extra={extra[:10]}")
    for name, specification in expected.items():
        size, member = normalized[name]
        with open_member(member) as stream:
            # Inspect only a small prefix before rejecting an incorrect size.
            if size != specification["size"]:
                prefix_bytes = stream.read(min(size, 1024))
                if specification["lfs"] and POINTER.fullmatch(prefix_bytes):
                    raise ValueError(f"LFS pointer instead of file content: {name}")
                raise ValueError(f"File size differs: {name}")
            digest, prefix_bytes = digest_stream(stream, size)
            if digest != specification["sha256"]:
                if specification["lfs"] and POINTER.fullmatch(prefix_bytes):
                    raise ValueError(f"LFS pointer instead of file content: {name}")
                raise ValueError(f"SHA-256 differs: {name}")


def verify_archive(path, repository, reference):
    commit, expected = expected_files(repository, reference)
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            entries = []
            for member in archive.infolist():
                mode = stat.S_IFMT(member.external_attr >> 16)
                if mode not in (0, stat.S_IFREG, stat.S_IFDIR):
                    raise ValueError("Archive symlinks/special files are not supported")
                entries.append((member.filename, member.file_size, member, member.is_dir()))
            verify_members(expected, entries, archive.open)
    else:
        with tarfile.open(path, "r:*") as archive:
            entries = []
            for member in archive:
                if not (member.isfile() or member.isdir()):
                    raise ValueError("Archive links/special files are not supported")
                entries.append((member.name, member.size, member, member.isdir()))
            verify_members(expected, entries, archive.extractfile)
    return {
        "status": "verified", "archive": path.name, "ref": reference, "commit": commit,
        "files_verified": len(expected),
        "lfs_files_verified": sum(value["lfs"] for value in expected.values()),
        "bytes_verified": sum(value["size"] for value in expected.values()),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", required=True, type=Path, help="Downloaded ZIP or TAR file")
    parser.add_argument("--ref", required=True, help="Local release tag or exact commit to compare")
    args = parser.parse_args()
    try:
        report = verify_archive(args.archive, Path(__file__).resolve().parent.parent, args.ref)
    except (OSError, ValueError, UnicodeError, EOFError, tarfile.TarError,
            zipfile.BadZipFile, RuntimeError) as exc:
        print(f"Release archive verification failed: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
