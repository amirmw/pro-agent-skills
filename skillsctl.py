"""Pro Agent Skills — Zero-dependency validator and multi-IDE installer CLI (`skillsctl`)."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple


DEFAULT_SKILLS_DIR = Path(__file__).resolve().parent / "skills"

TARGET_PATHS: Dict[str, Path] = {
    "antigravity": Path.home() / ".gemini" / "antigravity" / "skills",
    "agents": Path.home() / ".agents" / "skills",
    "claude": Path.home() / ".claude" / "skills",
    "codex": Path.home() / ".codex" / "skills",
}


@dataclass(frozen=True)
class SkillInfo:
    name: str
    description: str
    path: Path


def parse_frontmatter(skill_md: Path) -> Tuple[Optional[Dict[str, str]], List[str]]:
    """Parse minimal YAML frontmatter (name + description) cleanly with zero PyYAML dependency."""
    errors: List[str] = []
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, flags=re.DOTALL)
    if not match:
        return None, [f"{skill_md}: missing valid YAML frontmatter delimited by ---"]

    meta: Dict[str, str] = {}
    for line in match.group(1).splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in stripped:
            errors.append(f"{skill_md}: malformed frontmatter line '{stripped}'")
            continue
        key, val = stripped.split(":", 1)
        meta[key.strip()] = val.strip().strip('"').strip("'")

    if not meta.get("name"):
        errors.append(f"{skill_md}: missing required 'name' field")
    if not meta.get("description"):
        errors.append(f"{skill_md}: missing required 'description' field")
    if meta.get("name") and meta["name"] != skill_md.parent.name:
        errors.append(f"{skill_md}: frontmatter name '{meta['name']}' does not match folder '{skill_md.parent.name}'")
    return meta, errors


def discover_skills(skills_dir: Path = DEFAULT_SKILLS_DIR) -> Tuple[List[SkillInfo], List[str]]:
    """Load and validate all SKILL.md modules under skills_dir."""
    if not skills_dir.is_dir():
        return [], [f"Skills directory not found: {skills_dir}"]

    skills: List[SkillInfo] = []
    all_errors: List[str] = []
    for entry in sorted(skills_dir.iterdir()):
        if not entry.is_dir():
            continue
        skill_md = entry / "SKILL.md"
        if not skill_md.is_file():
            all_errors.append(f"{entry}: missing SKILL.md")
            continue
        meta, errs = parse_frontmatter(skill_md)
        all_errors.extend(errs)
        if meta and not errs:
            skills.append(SkillInfo(name=meta["name"], description=meta["description"], path=entry))
    return skills, all_errors


def install_skills(
    skills: List[SkillInfo],
    dest_root: Path,
    selected: Optional[List[str]] = None,
    dry_run: bool = False,
) -> List[Path]:
    """Copy chosen skills into target IDE/agent skills directory cleanly."""
    wanted = set(selected) if selected and "all" not in selected else {s.name for s in skills}
    available_names = {s.name for s in skills}
    unknown = sorted(wanted - available_names)
    if unknown:
        raise ValueError(f"Unknown skill(s): {', '.join(unknown)}")

    installed: List[Path] = []
    for skill in skills:
        if skill.name not in wanted:
            continue
        target = dest_root / skill.name
        if not dry_run:
            dest_root.mkdir(parents=True, exist_ok=True)
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(skill.path, target)
        installed.append(target)
    return installed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="skillsctl",
        description="Validate and install Pro Agent Skills for Antigravity, Claude Code, Codex CLI, or generic .agents setups.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List available curated SKILL.md packs.")
    p_list.add_argument("--json", action="store_true", help="Emit JSON output.")

    sub.add_parser("validate", help="Validate frontmatter and directory conventions for every skill.")

    p_inst = sub.add_parser("install", help="Install one or all skills into an agent runtime.")
    p_inst.add_argument("--target", choices=list(TARGET_PATHS.keys()), default="agents", help="Target agent home preset.")
    p_inst.add_argument("--dir", type=Path, default=None, help="Custom destination root overriding --target.")
    p_inst.add_argument("--skill", nargs="+", default=["all"], help="Specific skill names or 'all'.")
    p_inst.add_argument("--dry-run", action="store_true", help="Preview installation without modifying disk.")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    skills, errors = discover_skills()

    if args.command == "validate":
        if errors:
            for err in errors:
                print(f"[FAIL] {err}")
            return 1
        print(f"Validated {len(skills)} skills successfully with 0 errors.")
        return 0

    if args.command == "list":
        if errors:
            for err in errors:
                print(f"[WARN] {err}")
        if args.json:
            print(json.dumps([{"name": s.name, "description": s.description} for s in skills], indent=2))
            return 0
        for s in skills:
            print(f"- {s.name:<24} | {s.description}")
        return 0

    if args.command == "install":
        if errors:
            for err in errors:
                print(f"[FAIL] {err}")
            return 1
        dest = args.dir if args.dir is not None else TARGET_PATHS[args.target]
        installed = install_skills(skills, dest_root=dest, selected=args.skill, dry_run=args.dry_run)
        prefix = "[DRY-RUN] " if args.dry_run else ""
        for p in installed:
            print(f"{prefix}Installed -> {p}")
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
