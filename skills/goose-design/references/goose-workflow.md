# Goose workflow reference

Verified 2026-12-21 against the official goose docs (goose-docs.ai, skills
page) and 2026 guides that follow those docs (kipt.me goose guide read
2026-10-26 against v1.56.0; clients.dev goose page verified 2026-07-12;
skillopedia goose skill checked against v1.53.0). goose moves fast — re-check
commands against goose-docs.ai before scripting around them.

## What goose is

- Open-source, extensible, general-purpose AI agent: desktop app, CLI and
  API. Written in Rust, Apache 2.0. Coding is one use case; research,
  writing, automation and data analysis are first-class.
- Founded by Block. On 2026-04-07 Block donated goose to the Agentic AI
  Foundation (AAIF) at the Linux Foundation, alongside Anthropic's MCP and
  OpenAI's AGENTS.md (AAIF itself launched December 2025 with those three
  founding projects).
- Code moved `block/goose` → `aaif-goose/goose`; docs moved to
  goose-docs.ai. Old links redirect. Guides naming `block/goose` or
  block.github.io describe the pre-donation era.
- Architecture in three parts: interface (desktop/CLI), agent (the loop;
  one interface can run several agents), extensions (tools, all over MCP).

## Install and providers

- Desktop: macOS zip or `brew install --cask block-goose`; Linux DEB/RPM/
  Flatpak; Windows zip.
- CLI: `curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh | bash`
  (`CONFIGURE=false` skips interactive setup); macOS `brew install
  block-goose-cli`; Windows via PowerShell or Git Bash/MSYS2. Update with
  `goose update`.
- `goose configure` → Configure Providers → pick provider, paste key.
  15+ providers named in the README (Anthropic, OpenAI, Google, Ollama,
  OpenRouter, Azure, Bedrock…); some guides count 85+ including gateways.
  Local Ollama models avoid per-token cost and keep prompts on-machine.
- ACP providers wrap other agents (Claude Code, ChatGPT Plus/Pro
  subscriptions) through the Agent Client Protocol, passing goose
  extensions to them as MCP servers, with no per-token API costs.
  Limitation: `goose session resume` and `goose session fork` do not work
  with ACP providers yet.
- Settings: `~/.config/goose/config.yaml` (macOS/Linux);
  `%APPDATA%\Block\goose\config\config.yaml` (Windows). Provider keys live
  there — never in context files, shared recipes or prompts.
- Sessions: `goose session`, `goose session -n <name>`, `goose session -r`
  resumes the last; Ctrl+C exits; `/model` switches model,
  `/model --provider <name>` switches provider mid-session.

## Permission modes

| Mode | Behaviour | CLI |
| --- | --- | --- |
| Completely Autonomous | Modifies/deletes files, uses extensions, no approval | `/mode auto` |
| Smart Approval | Auto-approves low-risk, flags the rest | `/mode smart_approve` |
| Manual Approval | Asks before any tool or extension | `/mode approve` |
| Chat Only | No tools, no file changes | `/mode chat` |

- Docs warn: "Autonomous Mode is applied by default." Switch before
  pointing goose at a repo you care about.
- Default mode: desktop Settings → Chat → Default Mode; CLI
  `goose configure` → goose settings → goose mode.
- Subagents (parallel helpers goose spawns itself) only run in autonomous
  mode; disabled in the other three. Parallelism is therefore a
  permission decision.

## Context files: AGENTS.md and .goosehints

- Default: goose looks for both `AGENTS.md` and `.goosehints` at each
  level, loading from the working directory up to the repository root,
  plus nested files as it works in subfolders. One guide states the read
  order as AGENTS.md first, then .goosehints.
- Global `~/.config/goose/.goosehints` applies to every session; local
  hints win on conflict.
- Hints require the Developer extension enabled.
- `CONTEXT_FILE_NAMES` changes the list, e.g.
  `export CONTEXT_FILE_NAMES='["AGENTS.md", "CLAUDE.md", ".goosehints"]'`
  to reuse a Claude Code file.
- Inside a hints file, `@README.md` pulls the file into context
  immediately; a plain mention points goose to read it when needed.
- Design use: always-on constraints only (tokens, scale, breakpoint
  direction, one-accent rule). Procedures belong in skills, which load
  on match instead of taxing every request.

## Skills

- Native Agent Skills standard, compatible with Claude Desktop and other
  SKILL.md agents. Built-in platform extension enabled by default:
  originally the Skills extension (v1.16.0–v1.24.0), replaced by the
  Summon platform extension in v1.25.0+.
- Recommended locations:
  1. `~/.agents/skills/` — global, all sessions
  2. `.agents/skills/` — project-level
  3. `~/.agents/plugins/<plugin-name>/` — plugin-provided (Open Plugin
     skills namespaced `<plugin>:<skill>`)
- Backward compatibility: also discovers `.goose/skills/`,
  `.claude/skills/`, `~/.claude/skills/` and platform-specific config
  directories. Older layouts listed six directories in priority order
  (`~/.claude/skills`, `~/.config/agents/skills`, `~/.config/goose/skills`,
  `./.claude/skills`, `./.goose/skills`, `./.agents/skills`, later wins);
  current docs recommend the `.agents/skills` pair — commit there so
  Codex/Cursor/Amp share the same folder.
- Each skill: `<name>/SKILL.md` with YAML frontmatter `name` +
  `description`, optional supporting scripts/templates beside it.
- Discovery: name + description enter instructions at session start; full
  body loads when the request matches or the user asks by name
  ("use the goose-design skill"). CLI: `goose skills list` to see what
  was found, `/skills <name> …` to load directly.
- goose ships one built-in skill: `web-search`.
- Installers differ: `npx skills add <owner>/<repo> --skill <name> -a goose`
  targets `.goose/skills/` (project) and `~/.config/goose/skills/`
  (global). Both are still read, but verify with `goose skills list`;
  copying to `.agents/skills/` / `~/.agents/skills/` matches current docs.

## Extensions (MCP)

- Every extension is an MCP server; 70+ documented. Built-ins include
  `developer` (file edits + shell, on by default), `computercontroller`
  (web scraping, file caching, browser/desktop automation), `memory`,
  `tutorial`, `autovisualiser`, plus platform extensions such as
  `analyze`, `todo`, `summon` and extension manager.
- Add three ways: desktop Extensions sidebar toggles; `goose configure`
  → Add Extension; per-session flags `--with-builtin developer`,
  `--with-extension "npx -y some-mcp-server"`,
  `--with-streamable-http-extension <url>`. Also `goose://extension`
  deeplinks and in-session `/extension` / `/builtin` commands.
- Persistent config: `extensions` key in `~/.config/goose/config.yaml`.
  Types: `builtin`, `platform`, `stdio`, `streamable_http`. SSE is gone —
  migrate old SSE entries to `streamable_http`. Inline Python extensions
  also exist.
- Any MCP server used with another agent should work. To build one, write
  any MCP server (Python/TypeScript/Rust SDKs) and register it as `stdio`.
- goose scans external extension packages for known malware before
  starting them. Extensions run as separate processes.

## Recipes, headless runs, scheduling

- A recipe packages instructions + settings for sharing and rerunning:
  YAML (recommended) or JSON. Required: `title`, `description`, and at
  least one of `instructions` or `prompt`. Optional: `version`,
  `parameters` (key / input_type / requirement / description, referenced
  as `{{ key }}`), `extensions`, `settings` (provider/model),
  `sub_recipes`. Slash commands can map to recipes in config
  (`slash_commands:`), giving a team custom commands.
- Validate and preview before running:
  `goose recipe validate recipe.yaml`,
  `goose run --recipe recipe.yaml --params k=v --render-recipe`.
- Run: `goose run --recipe recipe.yaml --params project=./api`,
  `--interactive` to steer, `--output-format json` for scripts/CI.
- One-off headless: `goose run -t "prompt"`; instructions from file:
  `goose run -i plan.md`.
- Schedule: `goose schedule add --schedule-id daily-report --cron "0 0 9 * * *" --recipe-source ./recipes/daily-report.yaml`.
- Design use: package a proven design pass or audit as a recipe with
  parameters (client, page, register); watch it succeed interactively
  before giving it autonomous mode, CI or a cron schedule.

## Review

- `goose review` reviews the working tree against `HEAD`, or a range
  such as `main...HEAD`.
- Extra checks discovered from `.agents/checks/*.md`; scoped
  instructions from `.agents/REVIEW.md`; checks run in parallel.
- Flags: `--instructions` (add intent), `--files` (narrow),
  `--dry-run` (preview prompt), `--severity low` (show every finding).
- Design use: encode contrast pairs, breakpoint direction and the
  one-accent rule as `.agents/checks/` files so design diffs are
  reviewed against them.

## Migration table (older guide → current)

| Older guides say | Current goose |
| --- | --- |
| `block/goose`, block.github.io docs | `aaif-goose/goose`, goose-docs.ai (redirects) |
| Skills only in `.goose/skills/` / `~/.config/goose/skills/` | `.agents/skills/` + `~/.agents/skills/` recommended; old paths still read |
| Skills extension | Summon platform extension (v1.25.0+) |
| SSE MCP extensions | `streamable_http` (SSE removed) |
| `.goosehints` only | `AGENTS.md` + `.goosehints`, `CONTEXT_FILE_NAMES` to extend |
| No custom commands | Recipes mapped to slash commands in config |
| Block-governed | AAIF / Linux Foundation (donated 2026-04-07) |
