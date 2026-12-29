#!/usr/bin/env python3
"""Check submitted project files for common publication and citation problems.

This is a mechanical check. Manually review every file for private information
before submitting, because a script cannot recognize every private detail.

Usage: python3 scripts/check_publication.py projects/<slug>/
"""
import re
import sys
from pathlib import Path

PATTERNS = [
    (r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "email address", "fail"),
    (r"notion\.(?:so|com|site)|read\.readwise\.io|docs\.google\.com|drive\.google\.com", "possible private link", "fail"),
    (r"(?:/workspace/|/home/box/|/Users/)", "local file path", "fail"),
    (r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{20,}|-----BEGIN .*PRIVATE KEY-----", "possible secret", "fail"),
    (r"https?://(?:[a-z-]+\.)?wikipedia\.org", "Wikipedia citation", "fail"),
    (r"\[\[[^\]]+\]\]", "wikilink", "fail"),
    (r"\((?:book text|highlight|Eleanor's highlight)\)|\*?Interpretation:\*", "editorial metadata", "fail"),
    (r"\[TODO\]|%%\s*TODO|\[page\]|example\.org/document", "unfinished placeholder", "fail"),
]

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    files = []
    failures = 0
    for arg in sys.argv[1:]:
        p = Path(arg)
        if p.is_dir():
            if not (p / "sources.md").is_file():
                print(f"FAIL {p}: missing sources.md")
                failures += 1
            files.extend(sorted(q for q in p.rglob("*") if q.is_file()))
        elif p.is_file():
            files.append(p)
        else:
            print(f"FAIL {p}: path does not exist")
            failures += 1
    for p in files:
        if p.suffix.lower() != ".md":
            print(f"FAIL {p}: expected a Markdown file")
            failures += 1
            continue
        text = p.read_text(encoding="utf-8")
        for n, line in enumerate(text.splitlines(), 1):
            for pattern, label, _ in PATTERNS:
                if re.search(pattern, line, re.I):
                    print(f"FAIL {p}:{n}: {label}")
                    failures += 1
        refs = set(re.findall(r"\[\^([^\]]+)\](?!:)", text))
        defs = set(re.findall(r"^\[\^([^\]]+)\]:", text, re.M))
        for ref in sorted(refs - defs):
            print(f"FAIL {p}: footnote {ref} has no definition")
            failures += 1
        for ref in sorted(defs - refs):
            print(f"FAIL {p}: footnote {ref} is never referenced")
            failures += 1
        if p.name != "sources.md":
            source = p.parent / "sources.md"
            source_text = source.read_text(encoding="utf-8") if source.exists() else ""
            ids = {m.lower() for m in re.findall(r"^#{2,4}\s+([SU]\d+)\b", source_text, re.M)}
            for anchor in sorted(set(re.findall(r"sources\.md#([a-zA-Z0-9-]+)", text))):
                if anchor.lower() not in ids:
                    print(f"FAIL {p}: missing source entry {anchor}")
                    failures += 1
    print(f"publication-check: scanned {len(files)} files, {failures} failures")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
