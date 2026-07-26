"""Check relative Markdown links and local anchors without network access."""
from __future__ import annotations

import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)


def slug(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return re.sub(r"[\s-]+", "-", text).strip("-")


def anchors(path: pathlib.Path) -> set[str]:
    return {slug(value) for value in HEADING.findall(path.read_text(encoding="utf-8"))}


def main() -> int:
    errors: list[str] = []
    cache: dict[pathlib.Path, set[str]] = {}
    for source in DOCS.rglob("*.md"):
        text = source.read_text(encoding="utf-8")
        for raw in LINK.findall(text):
            target_text = raw.strip().split(maxsplit=1)[0].strip("<>")
            parsed = urllib.parse.urlsplit(target_text)
            if parsed.scheme or target_text.startswith(("mailto:", "#")):
                if target_text.startswith("#"):
                    wanted = urllib.parse.unquote(target_text[1:])
                    cache.setdefault(source, anchors(source))
                    if wanted not in cache[source]:
                        errors.append(f"{source.relative_to(ROOT)}: missing anchor #{wanted}")
                continue
            target_path = (source.parent / urllib.parse.unquote(parsed.path)).resolve()
            try:
                target_path.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{source.relative_to(ROOT)}: link escapes repository: {raw}")
                continue
            if not target_path.exists():
                errors.append(f"{source.relative_to(ROOT)}: missing target {raw}")
                continue
            if parsed.fragment and target_path.suffix.lower() == ".md":
                wanted = urllib.parse.unquote(parsed.fragment)
                cache.setdefault(target_path, anchors(target_path))
                if wanted not in cache[target_path]:
                    errors.append(f"{source.relative_to(ROOT)}: missing target anchor {raw}")
    for error in errors:
        print(error)
    print(f"Internal link check: {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

