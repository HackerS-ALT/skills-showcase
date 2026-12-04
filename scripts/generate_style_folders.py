#!/usr/bin/env python3
"""Generate per-style folders for the skills-showcase repo.

For each of the 86 styles in skills.json, creates:
    <repo>/styles/<family_key>/<slug>/
        SKILL.md            -- standalone skill for THIS style (generated)
        <style's own files> -- copied from the source skill (style.md,
                               style.json, prompt.txt, reference.html,
                               vendor/fonts, example/, demo/, kit.js, ...)

SKILL.md layout:
    header (name, parent, family, canvas, fonts, demo voice, description,
            best use cases, files in this folder, GitHub link)
    ## Style definition   -- the style's own style.md / STYLE.md, verbatim
                            (omitted for artem + cartoon: their SKILL.md
                             body IS the definition)
    ## Parent skill workflow -- the parent skill's SKILL.md body, with its
                            frontmatter + title stripped; for nafay the
                            library-wide "The 59 styles" table and the
                            "Per-style rules" summary are dropped (the
                            style's own style.md replaces them).

Nothing else in the repo is touched: no skills.json / index.html / app.js /
styles.css / assets changes. No video files are ever copied (none exist in
the source style dirs, but *.mp4/*.webm/*.mov/*.avi are excluded anyway).

Usage:
    python3 generate_style_folders.py [--repo PATH] [--dry-run]

Safety: refuses to run unless <repo>/.git exists and skills.json lists
exactly 86 skills; collects ALL missing source dirs first and exits 1
instead of building a partial tree.
"""

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

HOME = Path.home()
SRC_ROOT = HOME / "workspace" / "custom-skills"
# Default repo: the repo root when this script lives in <repo>/scripts/,
# otherwise the local clone used to build the showcase.
_SCRIPT_REPO = Path(__file__).resolve().parents[1]
DEFAULT_REPO = (
    _SCRIPT_REPO
    if (_SCRIPT_REPO / "skills.json").is_file()
    else HOME / "workspace" / "goals" / "skills-showcase-webpage" / "repo"
)
REPO_URL = "https://github.com/HackerS-ALT/skills-showcase"
SITE_URL = "https://hackers-alt.github.io/skills-showcase/"

PARENT_DISPLAY = {
    "nafay-style-library": "Nafay Style Library",
    "artem-animation-skills": "Artem Animation Skills",
    "cth-animate": "CTH Animate",
    "faceless-shorts": "Faceless Shorts",
    "ai-video-editor": "AI Video Editor",
    "cartoon-audio-short": "Cartoon Audio Short",
}

# slug -> source dir, by parent skill. cartoon-audio-short has no styles/
# subdir: the style IS the skill itself (SKILL.md + kit/).
SOURCE_DIR = {
    "nafay-style-library": lambda slug: SRC_ROOT / "nafay-style-library" / "styles" / slug,
    "artem-animation-skills": lambda slug: SRC_ROOT / "artem-animation-skills" / "skills" / slug,
    "cth-animate": lambda slug: SRC_ROOT / "cth-animate" / "styles" / slug,
    "faceless-shorts": lambda slug: SRC_ROOT / "faceless-shorts" / "styles" / slug,
    "ai-video-editor": lambda slug: SRC_ROOT / "ai-video-editor" / "styles" / slug,
    "cartoon-audio-short": lambda slug: SRC_ROOT / "cartoon-audio-short",
}

# Which file inside a style folder is the style's own definition.
STYLE_DEF_FILE = {
    "nafay-style-library": "style.md",
    "ai-video-editor": "style.md",
    "faceless-shorts": "STYLE.md",
    "cth-animate": "STYLE.md",
}

# Ground-truth file named in the "How to use" paragraph.
GROUND_TRUTH = {
    "nafay-style-library": "`reference.html` (the complete working reference file)",
    "faceless-shorts": "`example/index.html` (the style's working demo) and `STYLE.md`",
    "ai-video-editor": "`base.js` (the style's story code) and `style.md`",
    "cth-animate": "`demo/index.html` (the style's working demo) and `kit.js`",
    "artem-animation-skills": "`template.html` (rendered by `build.py`)",
    "cartoon-audio-short": "the kit in `kit/`",
}

# Parent SKILL.md location (artem + cartoon: the skill's own SKILL.md is the
# per-style body, so no separate parent file).
PARENT_SKILL = {
    "nafay-style-library": SRC_ROOT / "nafay-style-library" / "SKILL.md",
    "faceless-shorts": SRC_ROOT / "faceless-shorts" / "SKILL.md",
    "ai-video-editor": SRC_ROOT / "ai-video-editor" / "SKILL.md",
    "cth-animate": SRC_ROOT / "cth-animate" / "SKILL.md",
}

# Level-2 sections dropped from the nafay parent SKILL.md (library-wide, not
# per-style; the style's own style.md replaces the per-style summary).
NAFAY_DROP_SECTIONS = ("The 59 styles", "5. Per-style rules")

IGNORE = shutil.ignore_patterns(
    "*.mp4", "*.webm", "*.mov", "*.avi",
    "*backup*", "*.orig",
    "node_modules", "__pycache__", "*.pyc", ".git", ".DS_Store",
)


def strip_frontmatter(text: str) -> str:
    """Remove a leading YAML frontmatter block (--- ... ---) if present."""
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:].lstrip("\n")
    return text


def strip_first_h1(text: str) -> str:
    """Drop the first '# ...' heading line (the file's own title)."""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("# "):
            del lines[i]
            break
        if line.strip():
            break
    return "\n".join(lines).lstrip("\n")


def split_h2_sections(text: str):
    """Split markdown into (heading, body) level-2 sections.

    Returns (preamble, [(heading, body), ...]). Heading is the text after
    '## ' on the heading line; body is everything up to the next '## '.
    """
    parts = re.split(r"(?m)^## ", text)
    preamble = parts[0]
    sections = []
    for part in parts[1:]:
        heading, _, body = part.partition("\n")
        sections.append((heading.strip(), body))
    return preamble, sections


def parent_workflow(parent: str) -> str:
    """Parent SKILL.md body for a per-style SKILL.md (frontmatter + title
    stripped; nafay loses its library-wide sections)."""
    text = PARENT_SKILL[parent].read_text(encoding="utf-8")
    text = strip_frontmatter(text)
    text = strip_first_h1(text)
    if parent == "nafay-style-library":
        preamble, sections = split_h2_sections(text)
        kept = [
            (h, b) for (h, b) in sections
            if not any(h.startswith(drop) for drop in NAFAY_DROP_SECTIONS)
        ]
        text = preamble.rstrip() + "\n\n" + "".join(
            f"## {h}\n{b}" for h, b in kept
        )
    return text.strip() + "\n"


def skill_body(parent: str, source_dir: Path) -> str:
    """Body of an artem / cartoon skill's own SKILL.md (frontmatter + title
    stripped)."""
    text = (source_dir / "SKILL.md").read_text(encoding="utf-8")
    text = strip_frontmatter(text)
    text = strip_first_h1(text)
    return text.strip() + "\n"


def style_definition(parent: str, source_dir: Path) -> str:
    """The style's own style.md / STYLE.md, verbatim, title line stripped."""
    fname = STYLE_DEF_FILE[parent]
    text = (source_dir / fname).read_text(encoding="utf-8")
    return strip_first_h1(text).strip() + "\n"


def header(entry: dict, files: list[str]) -> str:
    slug = entry["slug"]
    parent = entry["family_key"]
    name = entry["name"]
    github_folder = f"{REPO_URL}/tree/main/styles/{parent}/{slug}"
    lines = []
    lines.append("---")
    lines.append(f"name: {slug}")
    lines.append(
        f"description: {name} — {PARENT_DISPLAY[parent]} style. "
        f"{(entry.get('description') or '').splitlines()[0][:160]}"
    )
    lines.append("---")
    lines.append("")
    lines.append(f"# {name} ({PARENT_DISPLAY[parent]})")
    lines.append("")
    lines.append(f"- **Style:** {name} (`{slug}`)")
    lines.append(f"- **Parent skill:** `{parent}`")
    lines.append(f"- **Family:** {entry.get('family', '')}")
    lines.append(
        f"- **Canvas:** {entry.get('resolution', '')} "
        f"({entry.get('orientation', '')})"
    )
    lines.append(f"- **Demo voice:** {entry.get('voice', '')}")
    lines.append(f"- **Showcase:** {SITE_URL} (open this style's card)")
    lines.append(f"- **Folder on GitHub:** {github_folder}")
    lines.append("")
    if entry.get("description"):
        lines.append(f"> {entry['description']}")
        lines.append("")
    if entry.get("best_use_cases"):
        lines.append("## Best use cases")
        lines.append("")
        for use in entry["best_use_cases"]:
            lines.append(f"- {use}")
        lines.append("")
    lines.append("## Files in this folder")
    lines.append("")
    lines.append("- `SKILL.md` — this file: how to use this style standalone.")
    for fname in files:
        lines.append(f"- `{fname}`")
    lines.append("")
    lines.append("## How to use this style")
    lines.append("")
    lines.append(
        f"Read the style definition below — it is the authority for the "
        f"look, motion, sound and keep-in-style rules. Build with the "
        f"ground truth in this folder, {GROUND_TRUTH[parent]}, following "
        f"the workflow below. Keep the medium the same and change only "
        f"the story, the words and the props for your topic."
    )
    lines.append("")
    return "\n".join(lines)


def build_skill_md(entry: dict, source_dir: Path, dest_dir: Path) -> str:
    parent = entry["family_key"]
    # Files in this folder (top level, after copy, before SKILL.md exists).
    files = sorted(
        (p.name + ("/" if p.is_dir() else ""))
        for p in dest_dir.iterdir()
        if p.name != "SKILL.md"
    )
    text = header(entry, files)
    if parent in ("artem-animation-skills", "cartoon-audio-short"):
        # The skill's own SKILL.md IS the definition + workflow.
        text += skill_body(parent, source_dir)
    else:
        text += "## Style definition\n\n"
        text += style_definition(parent, source_dir)
        text += "\n## Parent skill workflow\n\n"
        text += parent_workflow(parent)
    return text


def copy_style_files(parent: str, source_dir: Path, dest_dir: Path) -> int:
    """Copy a style's own files into dest_dir. Returns file count."""
    if parent == "cartoon-audio-short":
        # The style IS the skill: copy only the kit (SKILL.md is generated).
        dest_dir.mkdir(parents=True, exist_ok=True)
        shutil.copytree(
            source_dir / "kit", dest_dir / "kit",
            ignore=IGNORE, dirs_exist_ok=True,
        )
        count = sum(1 for _ in (dest_dir / "kit").rglob("*") if _.is_file())
        return count
    if parent == "artem-animation-skills":
        # Copy everything except the skill's own SKILL.md (generated below).
        dest_dir.mkdir(parents=True, exist_ok=True)
        shutil.copytree(
            source_dir, dest_dir, ignore=IGNORE, dirs_exist_ok=True,
        )
        (dest_dir / "SKILL.md").unlink(missing_ok=True)
        return sum(1 for _ in dest_dir.rglob("*") if _.is_file())
    shutil.copytree(source_dir, dest_dir, ignore=IGNORE, dirs_exist_ok=True)
    return sum(1 for _ in dest_dir.rglob("*") if _.is_file())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(DEFAULT_REPO))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    repo = Path(args.repo)
    skills_json = repo / "skills.json"

    if not (repo / ".git").is_dir():
        print(f"REFUSE: {repo} is not a git repo (no .git).", file=sys.stderr)
        return 2
    if not skills_json.is_file():
        print(f"REFUSE: {skills_json} not found.", file=sys.stderr)
        return 2
    data = json.loads(skills_json.read_text(encoding="utf-8"))
    skills = data["skills"]
    if len(skills) != 86:
        print(f"REFUSE: skills.json lists {len(skills)} skills, expected 86.",
              file=sys.stderr)
        return 2

    # Resolve every source dir first; fail before writing anything partial.
    jobs = []
    missing = []
    for entry in skills:
        parent = entry["family_key"]
        slug = entry["slug"]
        source = SOURCE_DIR[parent](slug)
        dest = repo / "styles" / parent / slug
        if not source.is_dir():
            missing.append(str(source))
        jobs.append((entry, source, dest))
    if missing:
        print("REFUSE: missing source dirs:", file=sys.stderr)
        for m in missing:
            print(f"  {m}", file=sys.stderr)
        return 2
    for parent, path in PARENT_SKILL.items():
        if not path.is_file():
            print(f"REFUSE: parent SKILL.md missing: {path}", file=sys.stderr)
            return 2

    total_files = 0
    total_bytes = 0
    for entry, source, dest in jobs:
        slug = entry["slug"]
        parent = entry["family_key"]
        if args.dry_run:
            n = sum(1 for _ in source.rglob("*") if _.is_file())
            print(f"[dry-run] styles/{parent}/{slug}/ <- {source} ({n} files)")
            continue
        n = copy_style_files(parent, source, dest)
        skill_md = build_skill_md(entry, source, dest)
        (dest / "SKILL.md").write_text(skill_md, encoding="utf-8")
        n_bytes = sum(p.stat().st_size for p in dest.rglob("*") if p.is_file())
        total_files += n + 1
        total_bytes += n_bytes
        print(f"styles/{parent}/{slug}/: {n + 1} files, "
              f"{n_bytes / 1024:.0f} KB, SKILL.md {len(skill_md)} chars")

    if args.dry_run:
        print(f"\nDry run OK: {len(jobs)} styles, nothing written.")
    else:
        print(f"\nDone: {len(jobs)} style folders, {total_files} files, "
              f"{total_bytes / 1024 / 1024:.1f} MB under {repo}/styles/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
