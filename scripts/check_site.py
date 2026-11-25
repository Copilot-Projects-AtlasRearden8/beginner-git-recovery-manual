#!/usr/bin/env python3
"""Check the static guide's local links and basic document structure."""

from html.parser import HTMLParser
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class DocumentCheck(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.title_text = []
        self.in_title = False
        self.has_main = False
        self.has_language = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.has_language = bool(attrs.get("lang"))
        if tag == "main":
            self.has_main = True
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag in {"a", "link"} and attrs.get("href"):
            self.links.append(attrs["href"])
        if attrs.get("src"):
            self.links.append(attrs["src"])
        if tag == "title":
            self.in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title_text.append(data)


def main():
    page = SITE / "index.html"
    if not page.is_file():
        print(f"Missing site entry page: {page}", file=sys.stderr)
        return 1

    parser = DocumentCheck()
    parser.feed(page.read_text(encoding="utf-8"))
    errors = []
    if not parser.has_language:
        errors.append("HTML document is missing a language attribute.")
    if not parser.has_main:
        errors.append("HTML document is missing a main landmark.")
    if not "".join(parser.title_text).strip():
        errors.append("HTML document is missing a title.")

    for href in parser.links:
        if href.startswith(("https://", "http://", "mailto:", "tel:")):
            continue
        if href.startswith("#"):
            target = href[1:]
            if target and target not in parser.ids:
                errors.append(f"Broken in-page link: {href}")
            continue
        path, _, fragment = href.partition("#")
        target_file = (page.parent / path).resolve()
        if not target_file.is_relative_to(SITE.resolve()):
            errors.append(f"Link escapes site directory: {href}")
        elif not target_file.is_file():
            errors.append(f"Missing local file: {href}")
        elif fragment and target_file.suffix == ".html":
            target_parser = DocumentCheck()
            target_parser.feed(target_file.read_text(encoding="utf-8"))
            if fragment not in target_parser.ids:
                errors.append(f"Broken local fragment: {href}")

    if errors:
        print("\n".join(f"FAIL: {error}" for error in errors), file=sys.stderr)
        return 1
    print(f"PASS: {page.relative_to(ROOT)} has a title, language, main landmark, and valid local links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
