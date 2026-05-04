## Description

<!-- What does this PR do? Link any related issues. -->

## Type of Change

- [ ] New plugin
- [ ] Plugin update (bug fix / feature)
- [ ] Infrastructure (scripts, CI, templates)
- [ ] Documentation

## Checklist

- [ ] `python scripts/validate_plugins.py --all` passes
- [ ] `ruff check scripts/ plugins/` passes (no lint errors)
- [ ] `plugin.json` name matches directory name
- [ ] Version bumped in `plugin.json` (if updating a plugin)
- [ ] `CHANGELOG.md` updated with new version entry
- [ ] `registry.json` updated to match plugin version
- [ ] All `SKILL.md` files have valid `name` + `description` frontmatter
- [ ] `LICENSE` file present in plugin directory

## Testing

<!-- How did you test this? What commands did you run? -->
