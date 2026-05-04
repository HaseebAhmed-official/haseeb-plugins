# Contributing to haseeb-plugins

Thanks for your interest in contributing! This guide covers everything you need to get started.

---

## Development Setup

1. **Clone the repo:**
   ```bash
   git clone https://github.com/HaseebAhmed-official/haseeb-plugins.git
   cd haseeb-plugins
   ```

2. **Install Python dev tools:**
   ```bash
   pip install ruff jsonschema pyyaml
   ```

3. **Run validation to make sure everything is green:**
   ```bash
   python scripts/validate_plugins.py --all
   ruff check scripts/ plugins/
   ```

---

## Contribution Types

### 1. New Plugin

Use the scaffold script to generate a new plugin from the template:

```bash
python scripts/scaffold_plugin.py
```

It will prompt you for a name, description, category, and skill names, then generate all the boilerplate. Fill in the TODOs, validate, and open a PR.

Alternatively, open a **New Plugin Proposal** issue first to discuss the idea before building.

### 2. Improve an Existing Plugin

Found a bug or want to add a feature to an existing plugin? Fork the repo, make your changes, and open a PR. Make sure to:
- Bump the version in `plugin.json` (patch for fixes, minor for features)
- Add an entry in the plugin's `CHANGELOG.md`
- Update `registry.json` version to match
- Run the validator before pushing

### 3. Fix Infrastructure

Scripts, CI workflows, templates, and docs are all fair game. Open a PR with a clear description of what you changed and why.

### 4. Report Issues

Use the issue templates to report bugs, request features, or propose new plugins. Be specific — include plugin name, skill name, and steps to reproduce.

---

## Commit Convention

Use [Conventional Commits](https://www.conventionalcommits.org/):

```
feat(uniassist-pro): add flashcard export to lecture-distiller
fix(uniassist-pro): correct Shannon capacity formula display
chore: update CI to Python 3.12
docs: add contribution examples
```

**Scopes:** use the plugin name (e.g., `uniassist-pro`) or `infra` for repo-level changes.

---

## Structure Rules

Every plugin must follow this structure:

```
plugins/<plugin-name>/
├── plugin.json        (required — name must match directory)
├── README.md          (required)
├── CHANGELOG.md       (required — must have entry for current version)
├── LICENSE            (required — MIT, includes HaseebAhmed-official)
├── skills/            (required — at least one skill)
│   └── <skill-name>/
│       └── SKILL.md   (required — must have name + description frontmatter)
└── shared/            (optional — scripts, references, assets)
```

Run `python scripts/validate_plugins.py --plugin <name>` to check all 15 validation rules.

---

## Pull Request Process

1. Create a feature branch: `feat/<plugin-name>/<description>`
2. Make your changes
3. Run validation and linting locally
4. Push and open a PR using the PR template
5. CI will run automatically — all checks must pass
6. A maintainer will review and merge

---

## Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to uphold these standards.
