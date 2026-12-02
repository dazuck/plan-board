# plan-board

A month-by-month planning board you build for yourself as a Claude artifact: trips sized by length, shaded by certainty, fed by your events and calendar.

**Tier:** 0 (gates per the owner's `~/Code/AGENTS.md`, not in this repo). Kit project, created 2026-12-02.

This project follows the owner's agent-kit protocol, `~/Code/active/agent-kit/protocol/PROTOCOL.md` (not in this repo). In Claude Code and Antigravity the kit's session-start hook puts it in your context; if it isn't there (Codex, or hooks off), read that file before doing anything else.

You are the owner and long-term maintainer of this project, and its design is up to you.

## Run and verify

- Run the demo: `python3 demo/build.py`, then open `demo/board.html`. The real board is a claude.ai artifact made from `skills/plan-board/index.html` (see the skill).
- Verify, the definition of done: `scripts/verify`

## Project rules

Only what an agent can't discover from the code. Keep this short, and delete lines that go stale.

- This repo is meant to be public. Nothing about the owner's own plans, calendar, family or accounts goes in it: no real card data, no personal paths or emails in the feeders. `scripts/privacy-check` (part of verify) blocks the terms in the private list at `~/.config/oss-guard/terms.txt`; it can't read images, so look at any new screenshot before committing it.
- The owner's live board and its feeders run from a private copy outside this repo. Changes to the page start here (`skills/plan-board/index.html`) and are republished to the live artifact from here.
- `demo/board.html` is built by `demo/build.py`; rebuild and commit it when the page or sample data changes.

## Non-goals

See `SPEC.md`.
