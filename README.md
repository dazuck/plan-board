> **Moved.** Plan Board now lives in [github.com/dazuck/skills](https://github.com/dazuck/skills/tree/main/skills/plan-board), one folder per skill. This repo is archived and keeps its history.

# Plan Board

A month-by-month planning page you build for yourself with Claude. One row per month, with columns for local outings, trips away and classes. A card's size is how long the thing is, its shade is how sure you are, and each month counts its escapes. A Month view puts plans on days, and an Events view collects suggestions from an events newsletter or your calendar for you to add or pass on.

![The Outlook view: months as rows, trips sized by length and shaded by certainty](docs/media/plan-board-outlook.webp)

[Watch it in use (25 seconds)](docs/media/plan-board-reel.mp4): moving a trip to another month, dating an outing, adding a pick from the events digest.

It isn't an app to sign up for. It's a page Claude publishes as your own [claude.ai artifact](https://claude.ai), with its own small database, seeded from your notes. The screenshots use sample data.

## Make your own

**With Claude Code:** install the plugin, then ask for a board.

```
/plugin marketplace add dazuck/plan-board
/plugin install plan-board@plan-board
```

Then: "Make me a plan board from these notes: …"

**In claude.ai:** paste [`skills/plan-board/SKILL.md`](skills/plan-board/SKILL.md) and [`skills/plan-board/index.html`](skills/plan-board/index.html) into a chat and ask Claude to follow the skill.

**Just look:** open [`demo/board.html`](demo/board.html) in a browser. It runs the same page on sample data, with nothing saved.

## What's here

- `skills/plan-board/`: the skill (how Claude builds and updates a board) and the page itself.
- `feeders/`: optional scheduled jobs that turn an events digest into suggestions and mirror a Google Calendar. Mac examples; see its README.
- `demo/`: sample data and a build script that makes the stand-alone demo.

## Make it yours

The first board was built in one evening for one family's way of planning: a thing a month to look forward to, trips sized by how long they are. Yours will want changes. Ask Claude to make them in your copy of the page.

MIT licensed.
