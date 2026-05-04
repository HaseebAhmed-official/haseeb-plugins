#!/usr/bin/env python3
"""
Plugin Validator — validates structure, schema, and content of plugins.

Usage:
    python scripts/validate_plugins.py --all
    python scripts/validate_plugins.py --plugin uniassist-pro
    python scripts/validate_plugins.py --all --report-file /tmp/report.md
"""

import argparse
import json
import re
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGINS_DIR = REPO_ROOT / "plugins"
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
KEBAB_RE = re.compile(r"^[a-z0-9][a-z0-9-]*[a-z0-9]$")


def validate_plugin(plugin_dir: Path) -> list[str]:
    """Validate a single plugin directory. Returns list of error strings."""
    errors = []
    name = plugin_dir.name

    # 1. Required files
    required = ["plugin.json", "README.md", "CHANGELOG.md", "LICENSE"]
    for f in required:
        if not (plugin_dir / f).exists():
            errors.append(f"Missing required file: {f}")

    # 2-10. plugin.json checks
    pj_path = plugin_dir / "plugin.json"
    if pj_path.exists():
        try:
            pj = json.loads(pj_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"plugin.json is not valid JSON: {e}")
            return errors  # Can't continue without valid JSON

        # 3. Name matches directory
        if pj.get("name") != name:
            errors.append(
                f"plugin.json name '{pj.get('name')}' does not match directory '{name}'"
            )

        # 4. Version is semver
        version = pj.get("version", "")
        if not SEMVER_RE.match(version):
            errors.append(f"Version '{version}' is not valid semver (X.Y.Z)")

        # 5. License non-empty
        if not pj.get("license"):
            errors.append("plugin.json missing 'license' field")

        # 6. Author is object with name + url
        author = pj.get("author")
        if not isinstance(author, dict):
            errors.append("plugin.json 'author' must be an object")
        elif not author.get("name") or not author.get("url"):
            errors.append("plugin.json 'author' must have 'name' and 'url' keys")

        # 7. Repository is object with type: git + url
        repo = pj.get("repository")
        if not isinstance(repo, dict):
            errors.append("plugin.json 'repository' must be an object")
        elif repo.get("type") != "git" or not repo.get("url"):
            errors.append(
                "plugin.json 'repository' must have type: 'git' and a 'url' key"
            )

        # 8. Skills non-empty array; paths exist
        skills = pj.get("skills", [])
        if not isinstance(skills, list) or len(skills) == 0:
            errors.append("plugin.json 'skills' must be a non-empty array")
        else:
            for s in skills:
                if not s.get("name") or not s.get("description"):
                    errors.append(
                        f"Skill entry missing 'name' or 'description': {s}"
                    )
                path = s.get("path")
                if path and not (plugin_dir / path).exists():
                    errors.append(f"Skill path does not exist: {path}")

        # 9. Keywords non-empty
        kw = pj.get("keywords", [])
        if not isinstance(kw, list) or len(kw) == 0:
            errors.append("plugin.json 'keywords' must be a non-empty list")

        # 10. Homepage contains repo reference
        homepage = pj.get("homepage", "")
        if "HaseebAhmed-official/haseeb-plugins" not in homepage:
            errors.append(
                f"plugin.json 'homepage' should reference "
                f"HaseebAhmed-official/haseeb-plugins, got: {homepage}"
            )

    # 11. CHANGELOG has matching version section
    cl_path = plugin_dir / "CHANGELOG.md"
    if cl_path.exists() and pj_path.exists():
        cl_text = cl_path.read_text(encoding="utf-8")
        pj = json.loads(pj_path.read_text(encoding="utf-8"))
        version = pj.get("version", "")
        if f"[{version}]" not in cl_text:
            errors.append(
                f"CHANGELOG.md has no section matching version [{version}]"
            )

    # 12. skills/ directory exists; each subdir has SKILL.md
    skills_dir = plugin_dir / "skills"
    if not skills_dir.is_dir():
        errors.append("Missing 'skills/' directory")
    else:
        for sd in sorted(skills_dir.iterdir()):
            if sd.is_dir():
                if not (sd / "SKILL.md").exists():
                    errors.append(f"skills/{sd.name}/ missing SKILL.md")

    # 13. Each SKILL.md has frontmatter with name + description
    if skills_dir.is_dir():
        for skill_md in sorted(skills_dir.rglob("SKILL.md")):
            text = skill_md.read_text(encoding="utf-8")
            if not text.startswith("---"):
                errors.append(
                    f"{skill_md.relative_to(plugin_dir)}: missing YAML frontmatter"
                )
                continue
            # Extract frontmatter
            parts = text.split("---", 2)
            if len(parts) < 3:
                errors.append(
                    f"{skill_md.relative_to(plugin_dir)}: malformed frontmatter"
                )
                continue
            fm = parts[1]
            if "name:" not in fm:
                errors.append(
                    f"{skill_md.relative_to(plugin_dir)}: frontmatter missing 'name'"
                )
            if "description:" not in fm:
                errors.append(
                    f"{skill_md.relative_to(plugin_dir)}: "
                    f"frontmatter missing 'description'"
                )

    # 14. LICENSE contains MIT and author
    lic_path = plugin_dir / "LICENSE"
    if lic_path.exists():
        lic_text = lic_path.read_text(encoding="utf-8")
        if "MIT" not in lic_text:
            errors.append("LICENSE does not contain 'MIT'")
        if "HaseebAhmed-official" not in lic_text:
            errors.append("LICENSE does not contain 'HaseebAhmed-official'")

    # 15. No __pycache__ or .pyc files
    for p in plugin_dir.rglob("__pycache__"):
        errors.append(f"Found __pycache__ directory: {p.relative_to(plugin_dir)}")
    for p in plugin_dir.rglob("*.pyc"):
        errors.append(f"Found .pyc file: {p.relative_to(plugin_dir)}")

    return errors


def main():
    parser = argparse.ArgumentParser(description="Validate haseeb-plugins structure")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--all", action="store_true", help="Validate all plugins")
    group.add_argument("--plugin", type=str, help="Validate a specific plugin by name")
    parser.add_argument(
        "--report-file", type=str, help="Write markdown report to file"
    )
    args = parser.parse_args()

    if args.plugin:
        plugin_dirs = [PLUGINS_DIR / args.plugin]
        if not plugin_dirs[0].is_dir():
            print(f"ERROR: Plugin directory not found: {plugin_dirs[0]}")
            sys.exit(1)
    else:
        if not PLUGINS_DIR.is_dir():
            print(f"ERROR: plugins/ directory not found at {PLUGINS_DIR}")
            sys.exit(1)
        plugin_dirs = sorted(
            [d for d in PLUGINS_DIR.iterdir() if d.is_dir()]
        )

    total_errors = 0
    report_lines = ["# Plugin Validation Report\n"]

    for pd in plugin_dirs:
        errors = validate_plugin(pd)
        status = "PASS" if not errors else "FAIL"
        total_errors += len(errors)

        print(f"\n{'='*50}")
        print(f"Plugin: {pd.name} — {status}")
        print(f"{'='*50}")

        report_lines.append(f"\n## {pd.name} — {status}\n")

        if errors:
            for e in errors:
                print(f"  ERROR: {e}")
                report_lines.append(f"- {e}")
        else:
            print("  All checks passed.")
            report_lines.append("All checks passed.\n")

    print(f"\n{'='*50}")
    print(f"Total: {len(plugin_dirs)} plugin(s), {total_errors} error(s)")
    print(f"{'='*50}")
    report_lines.append(
        f"\n---\nTotal: {len(plugin_dirs)} plugin(s), {total_errors} error(s)\n"
    )

    if args.report_file:
        Path(args.report_file).write_text("\n".join(report_lines), encoding="utf-8")
        print(f"\nReport saved to: {args.report_file}")

    sys.exit(1 if total_errors > 0 else 0)


if __name__ == "__main__":
    main()
