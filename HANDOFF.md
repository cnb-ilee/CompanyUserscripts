# Session handoff

Read this first in every new session; rewrite it at the end of a session when asked for a handoff.

Last updated: 2026-12-06

## Goal right now

Maintain Tampermonkey userscripts for KwickPOS (`*.kwickpos.com`) in `src/` with clean documentation and cross-agent `handoff` support.
Standing constraints (see `AGENTS.md`): preserve `// ==UserScript==` metadata blocks, keep userscripts in `src/` and docs in `docs/`, do not introduce a bundler or external npm dependencies without user approval, and verify script changes manually in Tampermonkey on `*.kwickpos.com`.

## Where things stand

- Branch: `main`, starting from a single initial-release commit tagged `v1.0.0` (2026-12-13); userscript `@version 1.0.0`. `origin` = personal repo; `company` = company repo (release snapshots only, via `promote.ps1`).
- Done: `src/`, `docs/`, `.agents/`, `.gitignore`, `AGENTS.md` (with `## Session handoff`) and `HANDOFF.md` are in place.
- Checks: `tests/test_userscripts.py` (pytest) validates the userscript headers — 3 passed on 2026-12-13. No build step or linter; behavior is tested manually in Tampermonkey on `*.kwickpos.com`.

## Next steps

1. When modifying `src/KwickPoSHideAdmin.user.js` or `src/KwickPoS_POS_Access_in_NewTab.js`, test the updated script in Tampermonkey on `https://*.kwickpos.com/*` before committing.

## Open questions

- None currently.

## Gotchas

- `docs/ANSWERS.md`, `docs/Q&A.md`, `docs/QUESTION.md`, `docs/README.md`, `docs/TODO.md`, and `docs/Tampermonkey_Userscript_Installation_Guide.docx` are local-only and ignored by `.gitignore` — do not force-add or reference them as tracked repo state.
- Userscripts run at `@run-at document-start` directly in the browser without transpilation or a bundler.
