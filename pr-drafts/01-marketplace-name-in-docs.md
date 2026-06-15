# PR Draft — Fix marketplace name in install instructions

- **Branch:** `fix/marketplace-name-in-docs`
- **Base:** `linxule/memex-plugin:main`
- **Commit:** `9bc7c70`

## Title

```
docs: fix marketplace name in install instructions (memex-plugins → memex-local)
```

## Body

```markdown
## Problem

Following the Quick Start fails at the install step. The docs say:

    /plugin marketplace add linxule/memex-plugin
    /plugin install memex@memex-plugins --scope user

But the marketplace declares its name as `memex-local` in
`.claude-plugin/marketplace.json`:

    { "name": "memex-local", ... }

So `add` registers the marketplace as `memex-local`, and the documented
install command fails:

    Marketplace "memex-plugins" not found

New users have to discover the correct name via the interactive `/plugin`
menu before they can install.

## Fix

Align the docs with the name the marketplace actually declares. Replace
all `memex@memex-plugins` references with `memex@memex-local`, and fix a
stale cache path in `CLAUDE.md`:

- `README.md` — Quick Start (GitHub + local-clone paths)
- `SETUP.md` — Quick Install + Uninstall
- `CLAUDE.md` — reinstall command + `cache/memex-plugins/` → `cache/memex-local/`

7 occurrences across 3 files; no functional/code changes.

## Verified

- `grep -rn "memex-plugins" --include="*.md"` → no matches remain
- `memex@memex-local` matches the `name` field in `.claude-plugin/marketplace.json`

## Note for maintainer

I fixed the **docs** to match the marketplace name because that's the
non-breaking direction — anyone who already installed did so under
`memex-local`. If you'd rather the public name be `memex-plugins`, the
alternative is to rename `marketplace.json`'s `name` instead, but that
breaks existing installs. Happy to flip the PR to that approach if you prefer.
```
