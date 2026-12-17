"""Ensure CLAUDE.md stays in sync with check-* recipes in `just qc`."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JUSTFILE_PATH = ROOT / "project.justfile"
CLAUDE_MD_PATH = ROOT / "CLAUDE.md"


def _qc_check_recipes() -> set[str]:
    justfile = JUSTFILE_PATH.read_text(encoding="utf-8")
    match = re.search(
        r"^qc:(.*?)(?=\n[^\s]|\Z)",
        justfile,
        re.MULTILINE | re.DOTALL,
    )
    assert match is not None, "Could not locate `qc:` recipe in project.justfile"
    return set(re.findall(r"\bcheck-[a-z0-9-]+\b", match.group(1)))


def test_claude_md_mentions_all_qc_check_recipes() -> None:
    """Fail if any check-* recipe in `just qc` is missing from CLAUDE.md."""
    claude_md = CLAUDE_MD_PATH.read_text(encoding="utf-8")
    qc_checks = _qc_check_recipes()
    assert qc_checks, "Expected at least one check-* recipe in `just qc`"

    missing = sorted(recipe for recipe in qc_checks if recipe not in claude_md)
    assert not missing, (
        "The following check-* recipes in `just qc` are not mentioned in CLAUDE.md: "
        + ", ".join(missing)
    )
