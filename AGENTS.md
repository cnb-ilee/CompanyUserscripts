# CompanyUserscripts — Agent Instructions

Tampermonkey userscripts for websites used at work. Today all scripts target KwickPOS (`*.kwickpos.com`): one collapses/toggles the left admin sidebar (`mylog` frame), one opens POS Access in a named new tab instead of a popup. (Renamed from KwickPosHideAdmin on 2026-12-13.)

## Session handoff

`HANDOFF.md` carries the state of the work from one session to the next, for any agent.

- At the start of a session, read `HANDOFF.md` before anything else and continue from its
  "Next steps". Open other files only when a step points to them.
- When the user asks for a handoff ("handoff", "update the handoff", "wrap up", or `/handoff`),
  rewrite `HANDOFF.md` in place with the sections Goal right now, Where things stand, Next steps,
  Open questions and Gotchas. Keep it under about 80 lines, link to files rather than copying
  them, drop anything finished, update "Last updated", and never record secrets or one-time codes.

## Tech Stack
- **Language / Runtime:** Vanilla JavaScript (ES6+) running in Tampermonkey (`@run-at document-start`)
- **Package Manager:** None (standalone browser userscripts; no build step)

## Standard Commands
- **Install:** Load `src/KwickPoSHideAdmin.user.js` and `src/KwickPoS_POS_Access_in_NewTab.js` in Tampermonkey (or install via Greasy Fork links in `README.md`).
- **Dev / Run:** Edit the `.js` userscript files in `src/` and reload in Tampermonkey / KwickPOS (`https://*.kwickpos.com/*`).
- **Test:** `.venv\Scripts\python -m pytest -q` checks every userscript header (`@name`, `@description`, `@version` as MAJOR.MINOR.PATCH, `@match` on kwickpos.com only); set up once with `python -m venv .venv; .venv\Scripts\pip install pytest`. Behavior still needs manual browser testing in Tampermonkey on `*.kwickpos.com`.
- **Lint / Format:** None configured.

## Project Structure
- `src/` — Userscript source files:
  - `src/KwickPoSHideAdmin.user.js` — Main userscript to collapse (`1%, 99%`) and toggle (`20%, 80%`) the `mylog` admin frameset.
  - `src/KwickPoS_POS_Access_in_NewTab.js` — Userscript to open POS Access in a new tab named after the merchant (`data-site`).
- `README.md` — Human-facing overview, prerequisites, Greasy Fork installation steps, and domain matching notes.
- `docs/` — Architecture notes, specs, and decisions.
- `.agents/` — Workspace-level agent rules and skills.

## Guardrails & Conventions
- Preserve Tampermonkey `// ==UserScript==` metadata blocks (`@match`, `@grant`, `@run-at`, `@version`, `@license`) at the top of each userscript.
- Keep userscripts in `src/` and documentation in `docs/`.
- Do not introduce a bundler or external npm dependencies without user approval.
- Verify changes manually in Tampermonkey on `*.kwickpos.com` before considering a script change complete.

## Version Control
- Default branch: `main`
- Remotes: `origin` = personal (`https://github.com/ilsun-lee/CompanyUserscripts.git`); `company` = company release repo (`https://github.com/cnb-ilee/CompanyUserscripts.git`), which only receives release snapshots made by `promote.ps1`.
- Keep commits focused and verify `git status` before committing.
