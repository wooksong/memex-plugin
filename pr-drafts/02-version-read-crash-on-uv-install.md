# PR Draft — CLI crashes on import when installed via `uv tool install` / pip

- **Branch:** `fix/version-read-crash-on-uv-install`
- **Base:** `linxule/memex-plugin:main`
- **Commit:** `f824285`

## Title

```
fix: CLI crashes on import when installed via `uv tool install` / pip
```

## Body

```markdown
## Problem

Following the Quick Start, the CLI crashes on **every** command:

    $ memex status
    Traceback (most recent call last):
      File ".../site-packages/memex/__init__.py", line 18, in _read_version
        with open(pyproject, "rb") as f:
    FileNotFoundError: [Errno 2] No such file or directory:
      '.../lib/python3.12/pyproject.toml'

`_read_version()` locates `pyproject.toml` at
`Path(__file__).parent.parent.parent`. That resolves correctly under the
`src/memex/` source layout (working vault, plugin cache), but **not** when
memex is installed as a real distribution via `uv tool install
git+https://...` — the exact command the Quick Start recommends. In that
layout the module lives in `site-packages/memex/`, where
`parent.parent.parent` is `.../lib/python3.12/` with no `pyproject.toml`.
The `open()` raises at *import* time, so the failure takes down every
command, including the `/memex:status` slash command.

## Fix

Make version resolution layout-agnostic and non-fatal:

1. Prefer `importlib.metadata.version("memex")` — present in installed
   distributions via `.dist-info` (verified: returns the correct version
   in a `uv tool install`).
2. Fall back to the existing `pyproject.toml` read for the source/cache
   layouts where metadata isn't registered.
3. Never raise on import — return `"0.0.0+unknown"` as a last resort so a
   missing version can't break the CLI again.

## Verified

- Before: `memex status` → `FileNotFoundError` at import
- After: `memex status` runs and returns index status JSON
- `uv tool` interpreter: `importlib.metadata.version("memex")` → `0.14.0`

## Note

The original docstring said "memex uses `package = false`, so
importlib.metadata is unreliable," but the installed tool *does* ship a
`memex-0.14.0.dist-info/`, so metadata is in fact available for the
installed case. The fallback preserves the source/cache behavior the
docstring was protecting.
```
