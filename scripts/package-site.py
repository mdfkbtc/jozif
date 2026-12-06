#!/usr/bin/env python3
"""Build a public-only ZIP from static pages and their local dependencies.

Usage: python scripts/package-site.py --output /outside/repository/pejona.zip
Requires Python 3 standard library only. Does not publish or deploy anything.
"""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
BASE_HOST = "www.pejona.sk"
PUBLIC_FILES = {"styles.css", "script.js", "robots.txt", "sitemap.xml", "llms.txt"}


def local_dependency(value):
    url = urlsplit(value)
    if url.netloc and url.netloc != BASE_HOST:
        return None
    if url.scheme and url.scheme not in {"https", "http"}:
        return None
    path = unquote(url.path).lstrip("/")
    if not path:
        return None
    target = (ROOT / path).resolve()
    if not target.is_relative_to(ROOT):
        raise ValueError(f"Dependency escapes website root: {value}")
    if target.suffix.lower() not in {".html", ".css", ".js", ".svg", ".png", ".webp", ".avif", ".jpg", ".jpeg", ".ico", ".woff", ".woff2"}:
        return None
    if not target.is_file():
        raise FileNotFoundError(f"Missing local dependency: {path}")
    return target


class Dependencies(HTMLParser):
    def __init__(self):
        super().__init__()
        self.files = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        values = [attrs[key] for key in ("src", "href") if attrs.get(key)]
        if tag == "meta" and attrs.get("property", attrs.get("name")) in {"og:image", "twitter:image"}:
            values.append(attrs.get("content", ""))
        for value in values:
            path = local_dependency(value)
            if path:
                self.files.add(path)


def collect_files():
    pages = sorted(ROOT.glob("*.html"))
    if not pages:
        raise ValueError("No HTML pages found")
    files = set(pages) | {ROOT / name for name in PUBLIC_FILES}
    for page in pages:
        parser = Dependencies()
        parser.feed(page.read_text(encoding="utf-8"))
        files.update(parser.files)
        # JSON-LD URLs are script data, not HTML src/href attributes.
        for value in re.findall(r'https://www\.pejona\.sk/[^\s"<>]+', page.read_text(encoding="utf-8")):
            path = local_dependency(value)
            if path:
                files.add(path)
    # Current CSS has no external assets; support local url() dependencies too.
    for css in list(files):
        if css.suffix == ".css":
            for value in re.findall(r"url\(\s*['\"]?([^)'\"\s]+)", css.read_text(encoding="utf-8")):
                path = local_dependency(value)
                if path:
                    files.add(path)
    for path in files:
        if not path.is_file():
            raise FileNotFoundError(path)
    return sorted(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="ZIP path outside the repository")
    output = parser.parse_args().output.expanduser().resolve()
    if output.is_relative_to(ROOT):
        parser.error("Choose an output path outside the repository")
    if output.suffix.lower() != ".zip":
        parser.error("Output must end in .zip")
    files = collect_files()
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, path.relative_to(ROOT).as_posix())
    with ZipFile(output) as archive:
        bad = archive.testzip()
        if bad:
            raise ValueError(f"Invalid ZIP entry: {bad}")
    print(f"Created {output} ({len(files)} public files)")


if __name__ == "__main__":
    main()
