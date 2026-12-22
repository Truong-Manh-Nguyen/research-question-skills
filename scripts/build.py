"""Check the skills and rebuild the ZIP files in dist/.

Usage:  python scripts/build.py
Run it after every edit, then upload the new ZIP files to ChatGPT or claude.ai.
Needs Python 3.9 or later and nothing else.
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
SKIP = {"evals", "__pycache__"}  # test cases stay out of the ZIP files


def frontmatter(text):
    """Return the settings at the top of SKILL.md as a dictionary."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    return dict(re.findall(r"^([\w-]+):[ ]*(.+)$", match.group(1), re.M))


def problems(folder):
    """List what would stop this skill from loading or uploading."""
    found = []
    skill_file = folder / "SKILL.md"
    if not skill_file.is_file():
        return ["SKILL.md is missing"]
    text = skill_file.read_text(encoding="utf-8")
    fields = frontmatter(text)
    name = fields.get("name", "")
    description = fields.get("description", "")
    if name != folder.name:
        found.append(f"name '{name}' differs from the folder name")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        found.append("name must be lowercase words joined by hyphens, 64 characters at most")
    if not 1 <= len(description) <= 1024:
        found.append(f"description has {len(description)} characters, the limit is 1024")
    if re.search(r"[<>]", description):
        found.append("description must not contain < or >")
    if re.search(r":\s|\s#", description):
        found.append("description must not contain a colon or # next to a space, or it breaks the YAML")
    if len(text.splitlines()) > 500:
        found.append("SKILL.md is longer than 500 lines")
    for link in set(re.findall(r"`((?:references|scripts|assets)/[\w./-]+)`", text)):
        if not (folder / link).is_file():
            found.append(f"SKILL.md points to {link}, which does not exist")
    for ref in (folder / "references").glob("*.md"):
        if f"references/{ref.name}" not in text:
            found.append(f"SKILL.md never mentions references/{ref.name}")
    return found


def package(folder):
    """Write dist/<skill>.zip with the skill folder at the top level."""
    target = DIST / f"{folder.name}.zip"
    files = [
        p for p in sorted(folder.rglob("*"))
        if p.is_file() and not SKIP & set(p.relative_to(folder).parts)
    ]
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            # A fixed date keeps the ZIP identical when nothing has changed.
            info = zipfile.ZipInfo(path.relative_to(SKILLS).as_posix(), (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes().replace(b"\r\n", b"\n"))
    return target, len(files)


def main():
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    failed = False
    for folder in folders:
        for problem in problems(folder):
            failed = True
            print(f"PROBLEM  {folder.name}: {problem}")
    if failed:
        print("Nothing was built. Fix the problems above and run this again.")
        return 1
    DIST.mkdir(exist_ok=True)
    for folder in folders:
        target, count = package(folder)
        print(f"built    {target.relative_to(ROOT).as_posix()}  ({count} files, {target.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
