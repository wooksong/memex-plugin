"""Memex - Personal knowledge base for Claude Code sessions."""
from pathlib import Path
import tomllib


def _read_version() -> str:
    """Best-effort version lookup that works across all install layouts.

    Prefer installed distribution metadata, which is present when memex is
    installed as a real package (`uv tool install`, pip). Fall back to
    reading pyproject.toml relative to this file, which works from the
    working vault and the plugin cache where the src/memex/ layout is
    preserved. Never raise on import: a missing version must not crash the
    CLI. (Regression: a bare FileNotFoundError here broke every command
    when memex was installed via `uv tool install`, since the installed
    layout has no pyproject.toml at parent.parent.parent.)
    """
    try:
        from importlib.metadata import version, PackageNotFoundError
        try:
            return version("memex")
        except PackageNotFoundError:
            pass
    except ImportError:
        pass

    try:
        pyproject = Path(__file__).resolve().parent.parent.parent / "pyproject.toml"
        with open(pyproject, "rb") as f:
            return tomllib.load(f)["project"]["version"]
    except (FileNotFoundError, KeyError, OSError):
        return "0.0.0+unknown"


__version__ = _read_version()
