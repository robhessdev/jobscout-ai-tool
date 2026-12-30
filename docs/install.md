# Install or use manually

## Choose what you need

You don't need a special account just to read the skill. A compatible AI assistant must have web search for current listings. For a private tracker, choose a local Markdown/CSV or an existing approved spreadsheet; no external tracker is required. This is a set of instructions, not executable job scraping or automation software.

### Codex

Download the repository ZIP from GitHub, then extract it to a temporary folder. Copy the entire inner `jobscout-ai-tool` folder to `.agents/skills/` under a project. The result should contain `.agents/skills/jobscout-ai-tool/SKILL.md`, `references/` and `assets/`. Reopen your project if the skill is not discovered. Use `$jobscout-ai-tool` or ask for a job search. Project skill discovery was tested on a disposable Codex project; web-enabled search is a separate requirement. Read the [official skill guide](https://developers.openai.com/plugins/concepts/skills).

### Claude Code

Copy the whole inner `jobscout-ai-tool` folder into your project's `.claude/skills/` so the entry point is `.claude/skills/jobscout-ai-tool/SKILL.md`. Use `/jobscout-ai-tool` or describe your task. Follow the [official skill documentation](https://code.claude.com/docs/en/skills) for the installed version. This format is documented but not independently tested in Claude Code.

### Other assistants, including ordinary chat

No special installation needed. Unzip, provide [SKILL.md](../jobscout-ai-tool/SKILL.md) and its referenced files as attachments or accessible project files, then give the quick-start prompt. If your assistant cannot browse, ask it to help establish criteria and assess listings you provide; it must clearly label their status as unverified until an original is checked.

### Safety and ongoing use

Use a fresh private project/workspace rather than storing your profile on GitHub. The skill never needs a password, tax ID, national ID or payment information to search. For repeat searches, ask the assistant to reuse your confirmed profile and deduplicate against your current tracker. Only request scheduling if supported by your tool. Check the original listing before applying; the assistant may be wrong or stale.
