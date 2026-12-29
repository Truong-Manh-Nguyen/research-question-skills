"""Verify packaged skills and the layout of eval cases without running an LLM.

Usage: python scripts/verify.py (Python 3.9+, standard library only).
"""
import json
import re
import sys
import zipfile

from build import DIST, ROOT, SKILLS, SKIP, problems


def check_archive(folder):
    archive = DIST / (folder.name + ".zip")
    expected = {
        p.relative_to(SKILLS).as_posix(): p
        for p in folder.rglob("*")
        if p.is_file() and not SKIP.intersection(p.relative_to(folder).parts)
    }
    try:
        with zipfile.ZipFile(archive) as package:
            if sorted(package.namelist()) != sorted(expected):
                yield f"{archive.name} has missing, extra or duplicate files"
                return
            for name, path in expected.items():
                if package.read(name) != path.read_bytes().replace(b"\r\n", b"\n"):
                    yield f"{archive.name} differs from {name}"
    except (OSError, zipfile.BadZipFile) as exc:
        yield str(exc)


def check_case(case):
    manifest = (case / "case.yaml").read_text(encoding="utf-8")
    if f"name: {case.name}" not in manifest.splitlines() or "expected_outcome:" not in manifest:
        yield f"{case.name} has an invalid name or missing expected outcome"
    scaffold = re.search(r"^\s*scaffold_script:\s*(\S+)", manifest, re.M)
    if scaffold and not (case / scaffold[1]).is_file():
        yield f"{case.name} has no {scaffold[1]}"
    graders = list((case / "graders").glob("*.md"))
    if not graders:
        yield f"{case.name} has no graders"
    for path in [case / "prompt.md", *graders]:
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n") or not text.partition("\n---\n")[2].strip():
            yield f"{path.relative_to(ROOT)} needs a header and body"


def check_section_signs():
    """Find section signs (U+00A7) that were turned into backticks before a number."""
    texts = [ROOT / "README.md", *(ROOT / "docs").rglob("*.md"), *SKILLS.rglob("*.md")]
    for path in sorted(texts):
        fenced = False
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("```"):
                fenced = not fenced
            # Closed inline code such as `1.3.0` is fine. A number left open is not.
            elif not fenced and re.search(r"`\d[^`\s]*(?=\s|$)", line):
                yield f"{path.relative_to(ROOT).as_posix()}:{number} has a backtick where a section sign belongs"


def main():
    errors = []
    plugin = ROOT / ".claude-plugin"
    metadata = json.loads((plugin / "plugin.json").read_text(encoding="utf-8"))
    market = json.loads((plugin / "marketplace.json").read_text(encoding="utf-8"))
    if metadata["name"] not in [p["name"] for p in market["plugins"]]:
        errors.append("Plugin is missing from marketplace")
    errors.extend(check_section_signs())
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not folders or {f.name for f in folders} != {z.stem for z in DIST.glob("*.zip")}:
        errors.append("Skill directories and distribution archives must match")
    for folder in folders:
        errors.extend(f"{folder.name}: {issue}" for issue in problems(folder))
        errors.extend(check_archive(folder))
        cases = sorted(p for p in (folder / "evals").iterdir()
                       if p.is_dir() and p.name != "results" and not p.name.endswith("-workspace"))
        if not cases:
            errors.append(f"{folder.name} has no eval cases")
        for case in cases:
            errors.extend(check_case(case))
        print(f"{folder.name}: {len(cases)} case folders")
    for error in errors:
        print(f"PROBLEM  {error}", file=sys.stderr)
    if errors:
        return 1
    print(f"Verified v{metadata['version']} archives and case layout. No model evaluations run.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
