# Spec: plan-board

Written 2026-12-02 from the Plan Board session of 2026-11-30 and Danny's call to make it open source (he chose "Plan Board repo first" of the open-source-by-default proposal). Product level: what and why, not how.

## Goal

Let anyone build their own Plan Board with Claude: a month-by-month planning page published as their own claude.ai artifact, seeded from their notes, optionally fed by an events digest and a Google Calendar. The repo is the public, generic version; Danny's own board keeps running from his private setup.

## What done looks like (and how `scripts/verify` proves it)

- The page runs on sample data with no page errors; cards render; a drag moves a card; the Month and Events views work (`scripts/check-demo.js`).
- No personal terms in any text file (`scripts/privacy-check`).
- The feeders parse (`py_compile`, `zsh -n`, `plutil -lint`) and the plugin manifest validates (`claude plugin validate`).
- Not checked by verify: that Claude, following the skill, publishes and seeds a working board. Checked by hand 2026-12-02 from Claude Code: published `index.html` as a new artifact, declared `{"db": {}}`, wrote the sample data (39 documents) and the board rendered and saved on claude.ai. Re-check after any change to the page's database code.

## Non-goals

- Hosting a service, accounts or a web app. The board lives in the user's own claude.ai artifact.
- Making the feeders portable beyond macOS. They are examples to adapt.
- Syncing Danny's live board or data into this repo.

## Failure modes (each becomes a test or a verify step)

| Failure | Decided behavior |
|---|---|
| A personal term lands in a text file | `privacy-check` fails verify and names the file and line |
| The page changes and the demo breaks | `check-demo.js` fails verify |
| No term list on this machine | `privacy-check` fails locally (skips on CI) |
| The artifact database isn't available (signed out, not declared) | The page says so and shows nothing editable (existing page behavior) |

## The ambitious direction

A board anyone can start by saying "make me a plan board" in Claude, with feeders that work from any calendar and any events source.

## Open questions

- Does Danny want the repo public now, after reviewing it? (Asked 2026-12-02.)
