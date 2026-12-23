# Release 1.0.0 and DOI publication

This guide covers the publication of the existing analysis and example evidence.
It does not rerun the six analytical phases or create new researcher approvals.
Retain all seventeen Phase 6 runs and their review/provenance chain. Follow the
[reproduction guide](docs/setup/reproduce_analysis.md) for analytical execution
and the [publication integrity note](docs/project/publication_editorial_integrity.md)
for the distinction between physical files and historical reviewed identities.

## Metadata before tagging

[CITATION.cff](CITATION.cff), [pyproject.toml](pyproject.toml) and
[uv.lock](uv.lock) identify version `1.0.0`. The citation file records the planned
release date, `2026-12-23`; update it before tagging if publication occurs on a
different date. No project license is declared. Do not assign a license to the
code or example data as an incidental release operation. Review the rights and
license metadata of the DOI record: omitting a repository license does not
ensure that an external service leaves its license field empty.

The DOI can be added to the default branch after archiving. That later edit does
not alter the tagged files or the existing DOI archive. Do not move the release
tag to retrofit a DOI into its citation file. If the DOI must occur inside the
first archived files, arrange a reserved DOI and the corresponding deposit
workflow before preparing the final commit.

## Generate documentation for the planned release tag

Run from the repository root in the synchronized project environment:

```bash
uv run --locked python setup/create_documentation_site.py --github-ref v1.0.0
```

This replaces `docs/docsite/`. Converted Markdown pages link to each other inside
the site. Other local files, directories and images link to GitHub at `v1.0.0`;
queries and fragments are retained. The option accepts URL-safe branch/tag names
or commit IDs; without it the development default is `main`. Explicit external
URLs already written in source Markdown are preserved, so review those
separately. A tag-pinned image still requires network access; the site is not an
offline copy of every image or dataset.

The tag does not need to exist while generating the pages. Commit the completed
sources and generated site, squash-merge to `main`, and place tag `v1.0.0` on the
resulting commit on `main`. Record that commit ID for archive verification. Do
not use the pre-squash branch commit as the release identity. Agents build only
from an isolated copy of permitted public Markdown, because the generator's
initial traversal precedes its exclusion filtering.

## GitHub and DOI-service preparation

1. Make the LFS objects for the release available on GitHub.
2. In GitHub repository settings, enable **Archives → Include Git LFS objects in
   archives** before requesting the archive. The committed `.gitattributes`
   already tracks CSV and Parquet files. Files hosted on an external LFS server
   are not included by this setting.
3. If using automatic Zenodo ingestion, connect and enable the repository in
   Zenodo before publishing the GitHub release. Review its metadata and license
   behavior before triggering publication.
4. Download the source archive for the final tag and verify it as below. After
   Zenodo ingestion, download the file actually stored by Zenodo and verify that
   file independently. An extra asset on GitHub is not evidence that the same
   content was preserved by the DOI service.

References: [GitHub LFS archive settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-git-lfs-objects-in-archives-of-your-repository),
[Zenodo repository connection](https://help.zenodo.org/docs/vcs/enable-repository/),
[Zenodo license metadata](https://support.zenodo.org/help/en-gb/24-github-integration/149-how-to-specify-a-license-for-a-software-record-on-github).

## Verify the downloaded archives

Use a checkout containing the final release commit and this verifier. Fetch the
release tag first if it is not already available locally. Substitute the actual
download paths; the verifier does not download anything:

```bash
.venv/bin/python -B setup/verify_release_archive.py --ref v1.0.0 --archive /path/to/github-release.zip
.venv/bin/python -B setup/verify_release_archive.py --ref v1.0.0 --archive /path/to/zenodo-release.zip
```

ZIP and TAR archives, including compressed TAR files, are supported. The verifier
allows a single outer directory such as GitHub's repository/tag wrapper. It reads
the selected commit directly from Git, so dirty working-tree files and missing
local LFS payloads do not redefine the expected release. All tracked regular
files must be present: ordinary Git blobs are compared by size and SHA-256; LFS
files are compared with the payload size and SHA-256 recorded in their committed
pointers. A downloaded LFS pointer is an error, not a successful data download.

Missing, additional, duplicate or corrupted files fail verification. Protected
paths, path traversal, archive links/special files and file/directory collisions
are rejected. No member is extracted. The verifier does not access the LFS cache,
execute notebooks, regenerate datasets or modify repository files. A reference
containing protected paths is rejected before its file contents are read.

Exit code `0` prints a JSON success report containing the resolved commit ID and
verified file/LFS counts and bytes. Exit code `1` reports a comparison or input
failure; exit code `2` indicates command-line misuse. Preserve the success report
and the SHA-256 of the downloaded archive alongside the release verification
record. Compare uncompressed member bytes: different ZIP packaging can produce
different whole-archive hashes for identical content.

This is a strict content/inventory check, not an executable-permission audit or
an independent validation of scientific findings. Git symlinks, submodules and
extended/malformed LFS pointers are unsupported and fail explicitly. Intentional
Git export transformations or exclusions also require separate handling; the
current `.gitattributes` declares only LFS filters. The actual GitHub and DOI
downloads remain unverified until these checks have run on those downloads.

After verification, cite the DOI for this specific version in the thesis. Keep
the release tag fixed; publish later file changes as a new version.
