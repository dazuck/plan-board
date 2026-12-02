# Decisions

Calls made on Danny's behalf. Newest first. Each entry: date, decision, why, how to reverse.

- 2026-12-02 — Sample data, not Danny's real board, for the demo and screenshots: real names, places and travel dates swapped, calendar reduced to holidays and generic items. The real board holds family plans, friends' names and when the family is away.
- 2026-12-02 — The page's hard-coded protected window (Danny's own dates) became an optional `settings/board.protected` list.
- 2026-12-02 — Feeders take every account, path and URL from a gitignored `feeders/config.env`; prompts say "the owner" with generic examples.
- 2026-12-02 — The demo pins its clock to 2026-12-02 so the sample months always show.
- 2026-12-02 — The page is a full HTML document (starts with `<!DOCTYPE html>`): the artifact server refuses content that doesn't read as HTML, so the fragment copied from the live board couldn't be published as-is. The demo injects its stand-in database after the viewport meta.
