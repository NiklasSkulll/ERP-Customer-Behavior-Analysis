"""Convert project documentation Markdown files to HTML and combine to a documentation site."""

import argparse
import re
import shutil
from pathlib import Path
from html import escape
from html.parser import HTMLParser
from urllib.parse import quote, unquote, urljoin, urlsplit, urlunsplit
from pygments.formatters import HtmlFormatter
from pygments.token import Text, Name

# Create a constant string containing the stylesheet
SITE_CSS = """
:root {
    color-scheme: dark;
    --page-bg: #0d1117;
    --panel-bg: #161b22;
    --surface-bg: #21262d;
    --text: #c9d1d9;
    --heading: #f0f6fc;
    --link: #79b8ff;
    --link-hover: #a5d6ff;
    --border: #30363d;
    --highlight: #3fcb7f;
}

* {
    box-sizing: border-box;
}

html {
    background: var(--page-bg);
}

body {
    max-width: 1100px;
    margin: 2rem auto;
    padding: clamp(1rem, 4vw, 3rem);
    background: var(--panel-bg);
    color: var(--text);
    font-family: system-ui, sans-serif;
    line-height: 1.7;
    overflow-wrap: anywhere;
    border-radius: 12px;
    box-shadow: 0 8px 32px #00000040;
}

h1, h2, h3, h4, h5, h6 {
    color: var(--heading);
    line-height: 1.3;
    margin-top: 1.8em;
}

h1 {
    margin-top: 0;
}

h2 {
    padding-bottom: 0.3em;
    border-bottom: 1px solid var(--border);
}

.highlight {
    color: var(--highlight);
}

a {
    color: var(--link);
    text-underline-offset: 0.2em;
}

a:hover {
    color: var(--link-hover);
}

a:focus-visible {
    outline: 2px solid var(--link);
    outline-offset: 3px;
}

.page-nav {
    margin-bottom: 1.5rem;
}

.back-link {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.4rem 0.75rem;
    color: var(--text);
    background: var(--surface-bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    font-size: 0.875rem;
    font-weight: 600;
    text-decoration: none;
}

.back-link:hover {
    color: var(--heading);
    border-color: var(--highlight);
}

code {
    padding: 0.15em 0.35em;
    background: var(--page-bg);
    border-radius: 4px;
    font-family: ui-monospace, monospace;
    font-size: 0.9em;
}

pre {
    padding: 1rem;
    overflow-x: auto;
    background: var(--page-bg);
    border-radius: 8px;
}

pre code {
    padding: 0;
    background: transparent;
}

blockquote {
    margin-inline: 0;
    padding: 0.5rem 1rem;
    border-left: 4px solid var(--highlight);
    background: var(--surface-bg);
}

table {
    display: block;
    max-width: 100%;
    overflow-x: auto;
    border-collapse: collapse;
    margin-block: 1.5rem;
}

th, td {
    padding: 0.65rem 1rem;
    border: 1px solid var(--border);
    text-align: left;
}

th {
    background: var(--surface-bg);
}

img {
    max-width: 100%;
    height: auto;
}

hr {
    border: 0;
    border-top: 1px solid var(--border);
    margin-block: 2rem;
}
"""

class ShellCommandFormatter(HtmlFormatter):
    """Highlight common external commands in shell code blocks."""

    COMMANDS = {
        "uv",
        "uvx",
        "git",
        "python",
        "python3",
        "pip",
        "serena",
        "pytest",
        "jupyter",
        "curl",
        "wsl",
        "code",
    }

    def __init__(self, **options):
        self.language = options.pop("lang_str", "")
        super().__init__(**options)

    def format_unencoded(self, tokensource, outfile):
        if self.language in {
            "language-bash",
            "language-sh",
            "language-zsh",
            "language-shell",
        }:
            tokensource = self._highlight_commands(tokensource)

        super().format_unencoded(tokensource, outfile)

    def _highlight_commands(self, tokensource):
        line_start = True

        for token, value in tokensource:
            if line_start and token is Text and value in self.COMMANDS:
                token = Name.Function

            yield token, value

            if "\n" in value:
                line_start = not value.rsplit("\n", 1)[-1].strip()
            elif value.strip():
                line_start = False

def set_link_targets(
    html_text: str, page_path: str, site_page_paths: set[str] | None = None,
) -> str:
    """Keep documentation navigation in this tab; open other links in new tabs."""
    internal_pages = {page_path} | (site_page_paths or set())
    line_offsets = [0]
    for line in html_text.splitlines(keepends=True):
        line_offsets.append(line_offsets[-1] + len(line))
    replacements = []

    class LinkParser(HTMLParser):
        def handle_starttag(self, tag, attrs):
            if tag != "a":
                return
            attributes = dict(attrs)
            if "href" not in attributes:
                return

            url = urlsplit(urljoin(page_path, attributes["href"] or ""))
            internal_link = (
                not url.scheme and not url.netloc
                and unquote(url.path) in internal_pages
            )
            attributes["target"] = "_self" if internal_link else "_blank"
            if not internal_link:
                rel = (attributes.get("rel") or "").split()
                attributes["rel"] = " ".join(dict.fromkeys([*rel, "noopener", "noreferrer"]))

            original = self.get_starttag_text()
            rendered = "<a" + "".join(
                f' {name}="{escape(value, quote=True)}"' if value is not None else f" {name}"
                for name, value in attributes.items()
            ) + ("/>" if original.endswith("/>") else ">")
            line, column = self.getpos()
            start = line_offsets[line - 1] + column
            replacements.append((start, start + len(original), rendered))

    parser = LinkParser(convert_charrefs=False)
    parser.feed(html_text)
    parser.close()
    for start, end, rendered in reversed(replacements):
        html_text = html_text[:start] + rendered + html_text[end:]
    return html_text


def main() -> int:
    # Create argument parser and the argument '--help'
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--github-ref", default="main",
        help="GitHub branch, tag or commit for external repository links (default: main).",
    )
    args = parser.parse_args()
    if (not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", args.github_ref)
            or any(part in ("", ".", "..") or part.endswith((".lock", "."))
                   for part in args.github_ref.split("/"))
            or ".." in args.github_ref):
        parser.error("--github-ref must be a nonempty URL-safe Git branch, tag or commit")

    # Resolve project root path, relative to this script
    project_root = Path(__file__).resolve().parent.parent

    # Resolve project doc paths as 'source_dir' and the 'target_dir' for the HTML results
    source_dir = project_root
    target_dir = project_root / "docs" / "docsite"
    build_dir = project_root / "docs" / "docsiteTEMP"
    if not source_dir.is_dir():
        parser.exit(status=1, message=f"Directory does not exist: {source_dir}\n")

    # Import HTML conversion package.
    try:
        import markdown
        from markdown.preprocessors import Preprocessor
        from markdown.treeprocessors import Treeprocessor
    except ImportError:
        parser.exit(status=1, message="Missing dependency. Install it with: uv add markdown\n")

    # Exclude these directory names anywhere in the repository
    excluded_names = {".git", ".venv", "venv", "node_modules"}
    excluded_paths = {
        target_dir,
        build_dir,
        project_root / "outputs" / ".exports",
        project_root / "data" / "data-prd",
        project_root / "src" / ".notebooks",
        project_root / "docs" / ".bachelor-thesis",
        project_root / "docs" / "literature" / ".literature-source-files",
        project_root / ".serena" / "memories",
        project_root / "outputs" / "exports" / "phase1" / "archive",
        project_root / "outputs" / "exports" / "phase2" / "archive",
        project_root / "outputs" / "exports" / "phase3" / "archive",
        project_root / "outputs" / "exports" / "phase4" / "archive",
        project_root / "outputs" / "exports" / "phase5" / "archive",
        project_root / "data" / "data-example" / "processed" / "phase4_taxonomy" / "archive",
    }

    sources = sorted(
        path
        for path in source_dir.rglob("*.md")
        if path.is_file()
        and not excluded_names.intersection(
            path.relative_to(source_dir).parts[:-1]
        )
        and not any(
            excluded in path.parents
            for excluded in excluded_paths
        )
    )

    # Start with an empty temporary build directory
    pages_dir = build_dir / "pages"
    try:
        if build_dir.exists():
            shutil.rmtree(build_dir)

        pages_dir.mkdir(parents=True)

    except OSError as exc:
        parser.exit(status=1, message=f"Error: Could not prepare '{build_dir}': {exc}\n")

    # Write the shared stylesheet for all generated pages
    stylesheet_path = build_dir / "style.css"
    try:
        stylesheet_path.write_text(SITE_CSS, encoding="utf-8")
    except OSError as exc:
        parser.exit(status=1, message=f"Error: Could not write stylesheet '{stylesheet_path}': {exc}\n")

    # Map each Markdown source to its generated HTML output path
    page_targets = {}
    for source in sources:
        relative_path = source.relative_to(source_dir)
        filename_parts = [relative_path.stem, *relative_path.parent.parts]
        filename = ".".join(filename_parts) + ".html"

        page_targets[source.resolve()] = pages_dir / filename

    site_page_paths = {"index.html"} | {
        path.relative_to(build_dir).as_posix() for path in page_targets.values()
    }

    class DocumentationPreprocessor(Preprocessor):
        """Normalize centered wrappers and list starts without changing sources."""

        centered_div = re.compile(
            r'''^([ ]{0,3}<div[ \t]+align[ \t]*=[ \t]*(?:"center"|'center'|center))[ \t]*>[ \t]*$''',
            re.IGNORECASE,
        )
        list_item = re.compile(r"^ {0,3}(?:[-+*]|[0-9]+\.)[ \t]+\S")
        quoted_list_item = re.compile(r"^ {0,3}>[ \t]*(?:[-+*]|[0-9]+\.)[ \t]+\S")

        def run(self, lines):
            # Fenced code is already stashed. Four-space-indented code and
            # wrappers with an explicit markdown attribute are left untouched.
            result = []
            for line in lines:
                # Separate bold section labels from the lists they introduce.
                if (self.list_item.match(line) and result
                        and re.fullmatch(r" {0,3}\*\*.+\*\*[ \t]*", result[-1])):
                    result.append("")
                # Python-Markdown needs a blank line before a quoted list.
                if (self.quoted_list_item.match(line) and result
                        and re.match(r"^ {0,3}>[ \t]*\S", result[-1])
                        and not self.quoted_list_item.match(result[-1])):
                    result.append(">")
                result.append(self.centered_div.sub(r'\1 markdown="1">', line))
            return result

    # Adjust Markdown-generated links before rendering the final HTML
    class RepositoryLinkProcessor(Treeprocessor):
        def run(self, root):
            for image in root.iter("img"):
                url = urlsplit(image.get("src", ""))

                # Preserve external image URLs
                if url.scheme or url.netloc or not url.path:
                    continue

                # Resolve repository-relative image paths
                image_source = (
                    project_root / unquote(url.path).lstrip("/")
                ).resolve()

                if not image_source.is_relative_to(project_root):
                    continue

                # Reference the raw image on GitHub
                repo_path = image_source.relative_to(project_root).as_posix()
                github_path = f"/NiklasSkulll/ERP-Customer-Behavior-Analysis/{args.github_ref}/{repo_path}"

                image.set(
                    "src",
                    urlunsplit((
                        "https",
                        "raw.githubusercontent.com",
                        quote(github_path),
                        url.query,
                        url.fragment,
                    )),
                )
            for link in root.iter("a"):
                href = link.get("href")
                if not href:
                    continue

                url = urlsplit(href)

                # Preserve external URLs and same-page section links
                if url.scheme or url.netloc or not url.path:
                    continue

                # The local links are relative to the repository root
                linked_source = (project_root / unquote(url.path).lstrip("/")).resolve()

                html_target = page_targets.get(linked_source)

                if html_target is not None:
                    # All generated document pages share the same folder
                    new_path = html_target.name
                else:
                    # Files outside the generated site are available on GitHub.
                    if not linked_source.is_relative_to(project_root):
                        continue
                    repo_path = linked_source.relative_to(project_root).as_posix()
                    view = "tree" if url.path.endswith("/") else "blob"
                    github_path = f"/NiklasSkulll/ERP-Customer-Behavior-Analysis/{view}/{args.github_ref}/{repo_path}"
                    link.set("href", urlunsplit(("https", "github.com", quote(github_path), url.query, url.fragment)))
                    continue

                # Preserve any query string and section fragment.
                link.set("href", urlunsplit(("", "", quote(new_path), url.query, url.fragment)))

    # Convert each Markdown source into an HTML page
    index_entries = {}
    for source in sorted(sources, key=lambda path: path.relative_to(source_dir).as_posix().casefold()):
        relative_path = source.relative_to(source_dir)
        output_path = page_targets[source.resolve()]

        # Convert into HTML
        try:
            markdown_text = source.read_text(encoding="utf-8")

            converter = markdown.Markdown(
                extensions=["extra", "toc", "codehilite"],
                extension_configs={
                    "codehilite": {
                        "pygments_style": "github-dark",
                        "pygments_formatter": ShellCommandFormatter,
                        "guess_lang": False,
                        "linenums": False,
                        "noclasses": True,
                    }
                },
            )
            # Run after fenced_code_block (25), before html_block (20).
            # "extra" includes the markdown-in-HTML extension.
            converter.preprocessors.register(
                DocumentationPreprocessor(converter),
                "documentation",
                24,
            )
            converter.treeprocessors.register(
                RepositoryLinkProcessor(converter),
                "repository_links",
                1,
            )

            html_content = converter.convert(markdown_text)

            title = escape(source.stem)

            html_page = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title}</title>
    <link rel="stylesheet" href="../style.css">
</head>
<body>
    <nav class="page-nav" aria-label="Site navigation">
        <a class="back-link" href="../index.html"><span aria-hidden="true">&larr;</span> Documentation overview</a>
    </nav>
    <main>
        {html_content}
    </main>
</body>
</html>
"""

            output_path.write_text(
                set_link_targets(
                    html_page, output_path.relative_to(build_dir).as_posix(), site_page_paths,
                ),
                encoding="utf-8",
            )

            page_url = quote(f"pages/{output_path.name}")
            label = escape(relative_path.as_posix())
            group = relative_path.parts[0] + "/" if len(relative_path.parts) > 1 else "Root"
            index_entries.setdefault(group, []).append(f'<li><a href="{page_url}">{label}</a></li>')
        except (OSError, UnicodeError) as exc:
            parser.exit(status=1, message=f"Error: Could not convert '{source}' to '{output_path}': {exc}\n")

    page_count = sum(len(entries) for entries in index_entries.values())
    print(f"Converted '{page_count}' Markdown files to HTML in '{pages_dir}'")

    # Build the overview from the successfully generated pages
    index_items = "\n".join(
        f'<p><strong>Documents in <span class="highlight">{escape(group)}</span>:</strong></p>\n<ul>\n'
        + "\n".join(index_entries[group])
        + "\n</ul>"
        for group in sorted(index_entries, key=lambda group: (group != "Root", group.casefold()))
    )

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Project documentation</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <main>
        <h1>Documentation of ERP-Customer-Behavior-Analysis</h1>
        <p>Browse the documentation for this repository.</p>
        <p><strong class="highlight">{page_count}</strong> documentation pages available.</p>
        <h2 id="table-of-contents">Table of contents</h2>
        <nav aria-labelledby="table-of-contents">
            {index_items}
        </nav>
    </main>
</body>
</html>
"""

    index_path = build_dir / "index.html"

    try:
        index_path.write_text(
            set_link_targets(index_html, "index.html", site_page_paths), encoding="utf-8",
        )
    except OSError as exc:
        parser.exit(status=1, message=f"Error: Could not write index '{index_path}': {exc}\n")

    print(f"Index site created: {index_path}")

    # Remove the previous generated path for the documentation site and replace it with the generated 'build_dir'
    try:
        if target_dir.exists():
            shutil.rmtree(target_dir)

        build_dir.replace(target_dir)
    except OSError as exc:
        parser.exit(status=1,
            message=(
                f"Error: Could not replace '{target_dir}': {exc}\n"
                f"The completed build remains at '{build_dir}'\n"
            ),
        )

    print(
        f"Documentation site directory created: {target_dir}\n"
        f"Documentation site created: {target_dir / 'index.html'}"
    )
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
