#!/usr/bin/env python3
"""Check every markdown link and anchor in the repo — exit 1 if any is broken.

What it checks:
  - whether a relative link's target file exists (.md, .sh, .json, images)
  - whether an #anchor matches the GitHub slug of a real heading
    (slug rules: lowercase, spaces→hyphens, punctuation/emoji dropped — non-ASCII letters kept;
     so an emoji-prefixed heading's slug starts with a hyphen, e.g. #-grill-me)

Run: python3 scripts/check-links.py   (no dependencies needed)
"""
import re
import subprocess
import sys
import pathlib
import urllib.parse
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Known false positives: *example* links inside the docs, not real links
ALLOWLIST = {
    ("CONTRIBUTING.md", "file.md"),
}


def github_slug(heading: str) -> str:
    heading = heading.strip().lstrip("#").strip()
    out = []
    for ch in heading.lower():
        cat = unicodedata.category(ch)
        if ch.isalnum() or cat.startswith(("L", "M")):
            out.append(ch)
        elif ch in " -":
            out.append("-")
        # everything else (punctuation, emoji, backticks) dropped
    return "".join(out)


def md_files():
    # git-tracked files only — gitignored drafts (docs/superpowers etc.) excluded
    out = subprocess.run(
        ["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True, check=True
    )
    for rel in out.stdout.splitlines():
        if rel:
            yield ROOT / rel


def headings_of(path: pathlib.Path) -> set:
    slugs, fence = set(), False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("```"):
            fence = not fence
        if not fence and re.match(r"^#{1,6} ", line):
            slugs.add(github_slug(line))
    return slugs


def main() -> int:
    files = list(md_files())
    headings = {p.resolve(): headings_of(p) for p in files}
    link_re = re.compile(r"\]\((?!https?://|mailto:)([^)#]+)?(#[^)]+)?\)")
    bad = []

    for md in files:
        rel_md = md.relative_to(ROOT).as_posix()
        fence = False
        for lineno, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("```"):
                fence = not fence
            if fence:
                continue
            for m in link_re.finditer(line):
                target_str, anchor = m.group(1), m.group(2)
                if target_str and (rel_md, target_str) in ALLOWLIST:
                    continue
                if target_str:
                    target = (md.parent / urllib.parse.unquote(target_str)).resolve()
                    if not target.exists():
                        bad.append(f"{rel_md}:{lineno}  broken file link → {target_str}")
                        continue
                else:
                    target = md.resolve()
                if anchor and target in headings:
                    slug = urllib.parse.unquote(anchor[1:])
                    if slug not in headings[target]:
                        bad.append(f"{rel_md}:{lineno}  broken anchor → {target_str or ''}{anchor}")

    if bad:
        print(f"❌ {len(bad)} broken link(s)/anchor(s):\n")
        print("\n".join(bad))
        return 1
    print(f"✅ All good — {len(files)} file(s), every link and anchor is alive.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
