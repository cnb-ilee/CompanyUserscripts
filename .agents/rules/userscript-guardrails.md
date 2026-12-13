# Userscript Guardrails

- Always preserve the `// ==UserScript==` metadata block at the top of `.user.js` / `.js` userscripts.
- Bump `@version` in the userscript header when making functional changes to a script.
- Keep userscripts dependency-free (vanilla browser JavaScript + Tampermonkey `GM_*` APIs only).
- Test changes manually in Tampermonkey on `https://*.kwickpos.com/*`.
