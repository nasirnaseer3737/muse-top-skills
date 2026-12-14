# OpenCode workflow — verified 2026-12-14

Sources read live for this skill: opencode.ai homepage (products, free
models, 200+ providers, Go subscription), OpenCode docs — Skills,
Permissions, Config and Migrate from V1 (opencode.ai/docs), the kept V1
docs — Agent Skills, Tools, Permissions, CLI, Intro
(opencode.ai/v1/docs), plus 2026 setup guides for the V1/V2 split.
Facts below are what those sources state; where V1 and V2 differ, both
are given and labelled.

## What OpenCode is

- Open-source (MIT) AI coding agent, repo `anomalyco/opencode`
  (formerly `sst/opencode`; the old path redirects). Developed in
  public; the homepage cites 220,000+ GitHub stars and 22M+ developers
  a month (December 2026).
- Surfaces: terminal TUI, desktop app (sessions, tabs, diffs, built-in
  browser, extensions), web interface (`opencode pair` prints a
  one-time link), mobile steering, IDE extension, headless
  `opencode run`, and SDKs for scripts/CI.
- Models: bring your own — 200+ providers connected in the TUI with
  `/connect` (API key, or sign-ins such as ChatGPT/Copilot), free
  built-in models with no account, OpenCode Go at $10/month, or local
  models. Switch any time with `/models`. You pay for the model, not
  the agent.
- Sessions can be undone (`/undo`, `/redo`), resumed, and shared
  (`/share` — manual by default, sharing is not automatic).

## Two release lines — check before copying config

As of late 2026 there are two lines, both installing an `opencode`
command, and they cannot sit side by side under that name:

| | OpenCode 2 (current) | OpenCode 1 |
| --- | --- | --- |
| Install | `curl -fsSL https://opencode.ai/v2/install \| bash` | `curl -fsSL https://opencode.ai/install \| bash` |
| npm | `@opencode/cli` | `opencode-ai` |
| Docs | opencode.ai/docs | opencode.ai/v1/docs |

The GitHub README and docs site lead with V2; most tutorials and some
integrations still describe V1. Existing `.opencode/` agent, command
and skill files keep working across the migration without changes —
what changed is configuration shape (permissions, below) and some
action names. Run `opencode --version` before trusting a snippet.

## Agents

- **Build** (default primary): full tool access — reads, edits, shell.
- **Plan** (primary): analysis only; file edits are denied except plan
  files (V1: `.opencode/plans/`; V2: `~/.opencode/plan`). Note the V1
  caveat: bash is allowed in Plan unless you restrict it in config.
- Switch primary agents with `Tab`. Subagents — built-in `general`
  and `explore` (plus hidden system agents for compaction/title/
  summary) — are called by the primary agent or directly with
  `@general` / `@explore`.
- **Custom agents:** one Markdown file per agent in
  `.opencode/agents/` (project) or `~/.config/opencode/agents/`
  (global), or inline in `opencode.json`. Frontmatter sets the model,
  tool permissions and `mode`: `primary` (Tab-reachable), `subagent`
  (`@name`-invoked) or `all`. `opencode agent list` shows what is
  loaded; `opencode agent create` scaffolds one interactively.
- Design use: a `design` primary agent with a frontier model and
  edit-ask permissions; an `audit` subagent with read-only tools for
  contrast/SEO/responsive sweeps.

## Instructions — AGENTS.md

- `/init` scans the repository and creates (or improves) `AGENTS.md`
  in the project root. Edit it down to build/test commands and rules
  the agent cannot infer, then commit it.
- `AGENTS.md` is the primary instruction file. `CLAUDE.md` is a
  fallback: if both exist locally, only `AGENTS.md` is used. Global
  instructions live in `~/.config/opencode/AGENTS.md`; OpenCode also
  reads `~/.claude/CLAUDE.md` unless disabled.
- Extra instruction files (shared standards, a gitignored personal
  file) are listed in `opencode.json` under `instructions` — paths or
  URLs — instead of duplicating text into every repo.
- Keep it short and ruthless: it loads into every session. Brief,
  tokens, never-dos, commands. Procedures belong in skills.

## Skills — discovery and loading

OpenCode reads the open Agent Skills standard. One folder per skill,
`SKILL.md` inside, YAML frontmatter with `name` (required in V1,
1–64 chars, lowercase alphanumeric with single hyphens, must match the
folder name) and `description` (required, 1–1024 chars). Optional:
`license`, `compatibility`, `metadata` (string-to-string map).

Discovery locations:

| Scope | Paths |
| --- | --- |
| Project | `.opencode/skills/<name>/SKILL.md` |
| Project compatibility | `.claude/skills/<name>/SKILL.md`, `.agents/skills/<name>/SKILL.md` |
| Global | `~/.config/opencode/skills/<name>/SKILL.md` |
| Global compatibility | `~/.claude/skills/<name>/SKILL.md`, `~/.agents/skills/<name>/SKILL.md` |

- For project skills OpenCode walks from the working directory up to
  the git worktree root, loading matches along the way — a repo-root
  skill covers subdirectories.
- Skills load on demand via the native `skill` tool: agents see names
  + descriptions, and load the full content only when relevant
  (progressive disclosure). The description is the advertisement —
  say what the skill does and when to use it.
- Supporting files (references, scripts, templates) sit beside
  `SKILL.md`; paths inside the skill are relative to its folder.
- V2 extras: a flat `skills/review.md` form is accepted beside the
  directory form; `metadata.opencode/autoinvoke: false` or
  `disable-model-invocation: true` hides a skill from the model's
  list while keeping it loadable explicitly by ID; extra local
  directories or HTTP catalogues can be added with the `skills` array
  in `opencode.json(c)`. The preferred layout stays
  `.opencode/skills/<skill-id>/SKILL.md`.
- Skill access is permissioned by name pattern: `allow` loads
  immediately, `ask` prompts, `deny` hides the skill from the agent.
  Wildcards work (`internal-*`). Per-agent overrides go in agent
  frontmatter or config.
- If a skill does not show up: `SKILL.md` spelled in all caps,
  frontmatter has `name` + `description`, names unique across all
  locations, and no `deny` permission hiding it.

## Configuration — opencode.json

- Project config is `opencode.json` (or `.jsonc`) at the repo root —
  not inside `.opencode/`. Global config lives in
  `~/.config/opencode/`; system/managed config in `/etc/opencode`
  (Linux) or `%ProgramData%\opencode` (Windows), which also loads
  `agents/`, `commands/`, `skills/` and `plugins/` machine-wide.
- Configs merge, later winning per key: remote org defaults, global,
  `OPENCODE_CONFIG`, project, `.opencode/` directories,
  `OPENCODE_CONFIG_CONTENT`, admin-managed files. The full schema is
  at opencode.ai/config.json — reference it with `"$schema"` for
  editor validation.
- `.opencode/` holds the file-based definitions: `agents/*.md`,
  `commands/*.md`, `skills/<name>/SKILL.md`, `plugins/` (plural
  forms; singular still accepted for backwards compatibility).
- Keep secrets out of committed config: provider keys belong in
  `/connect` auth storage (`opencode auth login` from the shell) or
  environment variables.

## Permissions — the guardrail you must write yourself

Defaults are permissive: in V1 all tools are enabled and run without
asking until you add rules. Add `permission` rules before letting the
agent touch a real repository.

- Each rule resolves to `allow`, `deny` or `ask`. Patterns use simple
  wildcards (`*` any run of characters, `?` exactly one). Rules are
  evaluated in order, **last match wins** — broad rule first, narrow
  exceptions after.
- V1 format groups effects by tool under `permission` (keys include
  `read`, `edit`, `bash`, `glob`, `grep`, `task`, `skill`,
  `webfetch`, `websearch`, `external_directory`, plus safety guards
  such as `doom_loop` and `lsp`). The legacy boolean `tools` config
  is deprecated since v1.1.1, merged into `permission`.
- V2 format is one ordered `permissions` array of
  `{action, resource, effect}` rules, making precedence explicit.
  Action names changed: `bash` → `shell`, `task` → `subagent`,
  `write`/`patch` → `edit`; `doom_loop` and `lsp` are not V2 actions.
  Any `deny` denies a multi-resource operation; otherwise any `ask`
  asks; otherwise it is allowed.
- Per-agent overrides: in the agent's Markdown frontmatter, or under
  `agents.<id>` in config. Admin-enforced restrictions belong in
  `policies`, not ordinary settings.
- Design-work starting point: allow the dev server, test command and
  `python3 scripts/check-contrast.py`; `ask` on edits, external
  directories and web fetches; `deny` skill patterns you do not want
  loaded. An instruction in `AGENTS.md` is advice to the model; a
  permission rule is enforced by the tool.

## Commands, MCP, plugins, headless

- **Custom commands:** `.opencode/commands/<name>.md` (or global
  `~/.config/opencode/commands/`) becomes `/<name>` in the TUI.
  `$ARGUMENTS` (or `$1`, `$2`) carries input; `!`-prefixed lines
  inject shell output; frontmatter can pin the agent and model. If
  you do something more than once a day, make it a command.
- **TUI basics:** `@` fuzzy-finds files to attach; a message starting
  with `!` runs a shell command into the conversation; leader key
  `ctrl+x` prefixes two-step shortcuts; `/connect`, `/init`,
  `/models`, `/undo`, `/redo`, `/share`.
- **MCP servers** are configured in `opencode.json` and managed with
  `opencode mcp`. A component/design-system lookup server belongs
  here; permissions can wildcard a whole server's tools to `ask`.
- **Plugins** are in-process JS/TS modules in `.opencode/plugins/`
  handling lifecycle events — hooks are code, not shell scripts or a
  JSON wiring file. Plugins extend behaviour; they do not bypass
  permission checks.
- **Headless:** `opencode run [message]` sends one prompt without the
  TUI, accepting `--agent`, `--model` and `--command` — the CI route
  for repeatable design checks. `opencode serve` / `opencode web`
  expose the backend; `opencode attach <url>` joins a running one.

## File map

```text
<project>/
├── AGENTS.md                  # brief, loaded every session (CLAUDE.md = fallback only)
├── opencode.json              # model, permissions, instructions, MCP (root, not in .opencode/)
└── .opencode/
    ├── agents/                # custom agents, *.md (mode: primary | subagent | all)
    ├── commands/              # slash commands, *.md ($ARGUMENTS, ! shell injection)
    ├── skills/<name>/SKILL.md # Agent Skills (also .claude/skills, .agents/skills)
    └── plugins/               # JS/TS lifecycle plugins

~/.config/opencode/            # global equivalents: opencode.json, AGENTS.md,
                               # agents/, commands/, skills/, plugins/
~/.agents/skills/              # shared global skills (also read by other agents)
~/.claude/skills/              # Claude-compatible global skills
```

## Design-session checklist

1. `opencode --version` — know whether this machine is V1 or V2.
2. `/init` once, then trim `AGENTS.md` to brief + tokens + commands.
3. Write `permission` rules before the first Build session.
4. Plan agent for exploration and the section plan; Build for one
   section at a time; `@` to attach files/screenshots, `!` for shell
   output.
5. Commit before risky changes; `/undo` for session-level rollback.
6. Turn step-11 verification into a `/design-check` command; run it
   headlessly with `opencode run --command design-check` in CI.
7. Judge the result in a real browser at 390px / 768px / 1440px —
   never from the terminal alone.
