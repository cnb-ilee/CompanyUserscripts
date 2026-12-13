"""Checks the Tampermonkey userscript headers in src/.

What it checks, for every src/*.js file:
- it starts with a `// ==UserScript==` ... `// ==/UserScript==` metadata block
- @name and @description are present
- @version is MAJOR.MINOR.PATCH (e.g. 1.0.0)
- every @match only targets kwickpos.com or its subdomains

Requirements: Python 3.10+ and pytest. The scripts themselves still need a
manual test in Tampermonkey on *.kwickpos.com (see AGENTS.md).
Run from the repo root:  pytest -q
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "src"
SCRIPTS = sorted(SRC.glob("*.js"))
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
KWICKPOS_MATCH = re.compile(r"^(\*|https?)://(\*\.)?kwickpos\.com/\*$")


def metadata(path: Path) -> dict[str, list[str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines and lines[0].strip() == "// ==UserScript==", f"{path.name} must start with // ==UserScript=="
    meta: dict[str, list[str]] = {}
    for line in lines[1:]:
        if line.strip() == "// ==/UserScript==":
            return meta
        m = re.match(r"^//\s*@(\S+)\s+(.*?)\s*$", line)
        if m:
            meta.setdefault(m.group(1), []).append(m.group(2))
    pytest.fail(f"{path.name} has no closing // ==/UserScript==")


def test_scripts_exist() -> None:
    assert SCRIPTS, "src/ should contain at least one userscript"


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
def test_userscript_header(script: Path) -> None:
    meta = metadata(script)
    assert meta.get("name"), "@name is required"
    assert meta.get("description"), "@description is required"
    assert SEMVER.match(meta.get("version", [""])[0]), "@version must be MAJOR.MINOR.PATCH"
    matches = meta.get("match", [])
    assert matches, "at least one @match is required"
    for pattern in matches:
        assert KWICKPOS_MATCH.match(pattern), f"@match {pattern!r} must target kwickpos.com only"
