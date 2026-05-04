#!/usr/bin/env python3
"""
Plugin Scaffolder — generate a new plugin from the template.

Usage:
    python scripts/scaffold_plugin.py
    python scripts/scaffold_plugin.py --name my-plugin --display-name "My Plugin" \
        --description "Does cool things" --category productivity --skills "skill-a,skill-b"
"""

import argparse
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGINS_DIR = REPO_ROOT / "plugins"
TEMPLATE_DIR = REPO_ROOT / "templates" / "new-plugin"
REGISTRY_PATH = REPO_ROOT / "registry.json"

SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
KEBAB_RE = re.compile(r"^[a-z0-9][a-z0-9-]*[a-z0-9]$")
CATEGORIES = ["education", "productivity", "dev-tools", "writing", "research", "other"]


def prompt_if_missing(value, prompt_text, validator=None, default=None):
    """Prompt the user if value is None."""
    if value is not None:
        return value
    while True:
        suffix = f" [{default}]" if default else ""
        raw = input(f"{prompt_text}{suffix}: ").strip()
        if not raw and default:
            raw = default
        if not raw:
            print("  This field is required.")
            continue
        if validator and not validator(raw):
            continue
        return raw


def validate_kebab(name):
    """Validate kebab-case name."""
    if not KEBAB_RE.match(name):
        print(f"  Name must be kebab-case (a-z, 0-9, hyphens). Got: {name}")
        return False
    return True


def validate_category(cat):
    """Validate category is in allowed list."""
    if cat not in CATEGORIES:
        print(f"  Category must be one of: {', '.join(CATEGORIES)}. Got: {cat}")
        return False
    return True


def validate_semver(ver):
    """Validate semver format."""
    if not SEMVER_RE.match(ver):
        print(f"  Version must be X.Y.Z format. Got: {ver}")
        return False
    return True


def replace_tokens(file_path: Path, replacements: dict):
    """Replace {{TOKEN}} placeholders in a text file."""
    try:
        text = file_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return  # Skip binary files
    for token, value in replacements.items():
        text = text.replace(f"{{{{{token}}}}}", value)
    file_path.write_text(text, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Scaffold a new plugin")
    parser.add_argument("--name", help="Plugin name (kebab-case)")
    parser.add_argument("--display-name", help="Display name")
    parser.add_argument("--description", help="Plugin description")
    parser.add_argument(
        "--category", help=f"Category: {', '.join(CATEGORIES)}"
    )
    parser.add_argument(
        "--skills", help="Comma-separated skill names (kebab-case)"
    )
    parser.add_argument("--version", default="1.0.0", help="Initial version")
    args = parser.parse_args()

    print("Plugin Scaffolder — haseeb-plugins\n")

    # Gather inputs
    name = prompt_if_missing(args.name, "Plugin name (kebab-case)", validate_kebab)
    display_name = prompt_if_missing(
        args.display_name, "Display name", default=name.replace("-", " ").title()
    )
    description = prompt_if_missing(args.description, "Description")
    category = prompt_if_missing(
        args.category,
        f"Category ({', '.join(CATEGORIES)})",
        validate_category,
    )
    version = prompt_if_missing(args.version, "Version", validate_semver, "1.0.0")

    skills_raw = prompt_if_missing(
        args.skills, "Skill names (comma-separated, kebab-case)"
    )
    skill_names = [s.strip() for s in skills_raw.split(",") if s.strip()]
    if not skill_names:
        print("ERROR: At least one skill name is required.")
        sys.exit(1)

    # Guard: refuse if plugin already exists
    target_dir = PLUGINS_DIR / name
    if target_dir.exists():
        print(f"ERROR: plugins/{name}/ already exists. Aborting.")
        sys.exit(1)

    # Check template exists
    if not TEMPLATE_DIR.is_dir():
        print(f"ERROR: Template directory not found: {TEMPLATE_DIR}")
        sys.exit(1)

    # Copy template
    print(f"\nCreating plugins/{name}/ from template...")
    shutil.copytree(TEMPLATE_DIR, target_dir)

    # Build skills JSON for plugin.json
    skills_json = json.dumps(
        [
            {
                "name": s,
                "path": f"skills/{s}/SKILL.md",
                "description": f"TODO: Describe what {s} does.",
            }
            for s in skill_names
        ],
        indent=4,
    )

    # Build skills list for README
    skills_list = "\n".join(
        [f"- **{s}** — TODO: describe" for s in skill_names]
    )

    today = date.today().isoformat()
    homepage = (
        f"https://github.com/HaseebAhmed-official/"
        f"haseeb-plugins/tree/main/plugins/{name}"
    )
    repo_url = "https://github.com/HaseebAhmed-official/haseeb-plugins.git"

    # Token replacements
    replacements = {
        "PLUGIN_NAME": name,
        "PLUGIN_DISPLAY_NAME": display_name,
        "PLUGIN_VERSION": version,
        "PLUGIN_DESCRIPTION": description,
        "PLUGIN_CATEGORY": category,
        "PLUGIN_HOMEPAGE": homepage,
        "PLUGIN_REPO_URL": repo_url,
        "SKILLS_JSON": skills_json,
        "SKILLS_LIST": skills_list,
        "SKILL_NAME": skill_names[0] if skill_names else "example-skill",
        "YEAR": str(date.today().year),
        "TODAY": today,
    }

    # Replace tokens in all text files
    for f in target_dir.rglob("*"):
        if f.is_file():
            replace_tokens(f, replacements)

    # Remove example skill, create actual skill directories
    example_dir = target_dir / "skills" / "example-skill"
    if example_dir.exists():
        # Read the template SKILL.md before removing
        template_skill_text = (example_dir / "SKILL.md").read_text(encoding="utf-8")
        shutil.rmtree(example_dir)

    for s in skill_names:
        skill_dir = target_dir / "skills" / s
        skill_dir.mkdir(parents=True, exist_ok=True)
        # Write a SKILL.md with the skill name substituted
        skill_text = template_skill_text.replace(skill_names[0], s)
        (skill_dir / "SKILL.md").write_text(skill_text, encoding="utf-8")

    # Append to registry.json
    if REGISTRY_PATH.exists():
        registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    else:
        registry = {
            "$schema": "./registry.schema.json",
            "registry_version": "1.0.0",
            "plugins": [],
        }

    registry["plugins"].append(
        {
            "name": name,
            "display_name": display_name,
            "version": version,
            "description": description,
            "category": category,
            "author": {
                "name": "HaseebAhmed-official",
                "url": "https://github.com/HaseebAhmed-official",
            },
            "license": "MIT",
            "homepage": homepage,
            "repository": {"type": "git", "url": repo_url},
            "skills": [
                {"name": s, "description": f"TODO: Describe {s}"}
                for s in skill_names
            ],
            "keywords": [name],
            "install_command": (
                f"claude plugin install https://github.com/"
                f"HaseebAhmed-official/haseeb-plugins/"
                f"tree/main/plugins/{name}"
            ),
            "created_at": today,
            "updated_at": today,
            "status": "active",
        }
    )

    REGISTRY_PATH.write_text(
        json.dumps(registry, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # Print results
    print("\nCreated files:")
    for f in sorted(target_dir.rglob("*")):
        if f.is_file():
            print(f"  {f.relative_to(REPO_ROOT)}")

    print(f"\nUpdated: registry.json (added '{name}' entry)")
    print("\nNext steps:")
    print(f"  1. Fill in TODOs in plugins/{name}/")
    print(f"  2. python scripts/validate_plugins.py --plugin {name}")
    print(f"  3. git add plugins/{name}/ registry.json")
    print(f'  4. git commit -m "feat({name}): add initial release v{version}"')
    print(f"  5. Open a PR and let CI validate")


if __name__ == "__main__":
    main()
