# haseeb-plugins

[![Plugins](https://img.shields.io/badge/plugins-1-blue)](plugins/)
[![Skills](https://img.shields.io/badge/skills-4-green)](plugins/uniassist-pro/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/HaseebAhmed-official/haseeb-plugins/validate-plugins.yml?label=CI)](https://github.com/HaseebAhmed-official/haseeb-plugins/actions)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)
[![Code of Conduct](https://img.shields.io/badge/code%20of%20conduct-contributor%20covenant-purple)](CODE_OF_CONDUCT.md)

A Claude Code plugin marketplace by [HaseebAhmed-official](https://github.com/HaseebAhmed-official) — education, productivity, and more.

---

## Plugins

| Plugin | Category | Skills | Version | Description |
|--------|----------|--------|---------|-------------|
| [uniassist-pro](plugins/uniassist-pro/) | Education | 4 | 1.0.0 | AI-powered university assistant for CS/IT students — assignments, lectures, exams, and tutoring |

## Install

```bash
claude plugin install https://github.com/HaseebAhmed-official/haseeb-plugins/tree/main/plugins/uniassist-pro
```

---

## UniAssist Pro — Skills

| Skill | What it does |
|-------|-------------|
| **assignment-helper** | Create and validate CS/IT assignments, GDBs, and quizzes with programmatic math verification |
| **lecture-distiller** | Transform lecture slides into structured notes, concept maps (SVG), and flashcard decks |
| **exam-prep** | Adaptive practice questions using Bloom's taxonomy (6 levels) with difficulty tracking |
| **study-mode** | Socratic tutoring toggle — guides you through problems with questions and hints |

---

## For Plugin Authors

Want to add your own plugin to this marketplace?

1. **Scaffold a new plugin:**
   ```bash
   python scripts/scaffold_plugin.py
   ```
   It will prompt for name, category, and skills, then generate all the boilerplate from the template.

2. **Fill in the TODOs** in the generated files.

3. **Validate:**
   ```bash
   python scripts/validate_plugins.py --plugin your-plugin-name
   ```

4. **Open a PR** — CI will validate structure, schema, lint, and frontmatter automatically.

Or start with an issue: use the [New Plugin Proposal](https://github.com/HaseebAhmed-official/haseeb-plugins/issues/new?template=new_plugin_proposal.yml) template.

See [CONTRIBUTING.md](CONTRIBUTING.md) for full details.

---

## License

[MIT](LICENSE)
