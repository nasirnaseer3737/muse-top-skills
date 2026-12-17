# Roo Code workflow — modes, files, approvals, migration

Verified 2026-12-17 against the frozen official documentation
(roocodeinc.github.io, last modified 2026-05-15) and 2026 Roo Code
guides, reviews and migration references.

## Status: shut down, frozen, forked

- Roo Code: open-source (Apache-2.0) AI coding agent for VS Code,
  forked from Cline in October 2024; grew past 24,000 GitHub stars.
- **Shut down 2026-05-15.** Final release v3.54.0 the same day;
  repository archived and read-only; Roo Code Cloud and the Roo Code
  Router removed; team moved to Roomote, a cloud agent; roocode.com
  redirects there.
- The extension may still be listed on the VS Code Marketplace and
  Open VSX at v3.54.0 and still runs if installed — but no updates,
  no security fixes, and every provider API has moved on since.
- Successors named by the Roo README itself: **Zoo Code** (community
  fork by former contributors, reads Roo files unchanged) and
  **Cline** (the project Roo was forked from). **Kilo Code** (a 2025
  Roo fork, since rebuilt) is the third common landing spot.

## Modes are permission sets

Four tool groups: `read` (read/list/search files), `edit` (create and
modify, optionally restricted by file regex), `command` (terminal),
`mcp` (MCP servers). A mode binds a persona to a set of groups.

| Mode | Slug | Tool groups | Design use |
| --- | --- | --- | --- |
| Code (default) | `code` | read, edit, command, mcp | Build sections; full access |
| Ask | `ask` | read, mcp | Cold review; cannot edit or run |
| Architect | `architect` | read, mcp, edit (Markdown only) | Plan register, sections, tokens into `design-plan.md` |
| Debug | `debug` | read, edit, command, mcp | Layout bugs; diagnostic instructions, confirm before fixing |
| Orchestrator | `orchestrator` | none — `new_task` only | Boomerang: split multi-page work into subtasks per mode |

Switching: dropdown beside the chat input; slash commands at the start
of a message (`/architect`, `/code`, `/ask`, `/debug`,
`/orchestrator`); Cmd+. (macOS) / Ctrl+. cycles; or accept a switch
the agent suggests.

**Sticky models:** each mode — built-in or custom — remembers the last
model used with it and re-selects it on switch. Strong reasoning model
on Architect/design, fast cheap model on Code.

## Custom modes

- Project modes: `.roomodes` at the workspace root, YAML (preferred —
  regex without double-escaping) or JSON. Committable; team-shared.
- Global modes: `custom_modes.yaml` in extension settings
  (`~/.roo/custom_modes.yaml`; legacy `custom_modes.json`).
- Fields: `slug` (`/^[a-zA-Z0-9-]+$/`, also names the rules folder),
  `name`, `roleDefinition`, `customInstructions`, `groups` — where
  `edit` can carry a file-regex restriction.
- A custom mode with a built-in's slug overrides that built-in.
- Design-mode example shape: slug `design`, groups `read`, `command`,
  `mcp`, and `edit` restricted to `\.(css|scss|html|md)$` — a restyle
  that cannot rewrite application logic. Rules for it live in
  `.roo/rules-design/`.

## File map

```text
<project-root>/
├── AGENTS.md                  auto-loaded (roo-cline.useAgentRules, default on;
│                              AGENT.md fallback) — the portable layer
├── .roomodes                  custom mode definitions (YAML or JSON)
├── .rooignore                 gitignore-style file-access control
└── .roo/
    ├── rules/                 always-on rules, all modes (recursive, alphabetical)
    ├── rules-{slug}/          mode-specific rules (e.g. rules-design/)
    ├── commands/              custom slash commands (filename = command name)
    ├── skills/<name>/SKILL.md Agent Skills, on demand (highest priority)
    ├── skills-{mode}/         mode-specific skills
    └── mcp.json               project MCP servers (committable)
cross-agent + legacy:
├── .agents/skills/<name>/SKILL.md   shared Agent Skills path
├── .roorules                  fallback when .roo/rules/ is missing/empty
└── .roorules-{slug}           mode fallback
global: ~/.roo/rules/, ~/.roo/rules-{slug}/, ~/.roo/commands/,
        ~/.roo/skills/, ~/.agents/skills/, custom_modes.yaml
```

Precedence notes: workspace rules beat global rules on conflict;
project skills override global skills; `.roo/skills` outranks
`.agents/skills`. Skill rules match the Agent Skills standard: `name`
equals folder, 1–64 lowercase letters/numbers/hyphens, description
1–1,024 characters.

## Approvals and command lists

- Default: ask before everything — reads, edits, commands, browser,
  MCP. Auto-approve is opt-in per category (reads, edits, commands,
  browser, MCP, mode switches, subtasks, follow-up questions);
  toggle with Cmd+Alt+A / Ctrl+Alt+A.
- Docs rate auto-approved edits and commands **high risk**. Advisory
  history backs that up: a default auto-approved `npm install`
  (removed in 3.26.0), command-prefix matching bugs (process
  substitution / `&` appends), a `.rooignore` symlink bypass, and
  prompt-injection writes to VS Code settings or `.roo/mcp.json`
  leading to code execution. Fixes added opt-ins for writes to Roo
  configuration files — but the frozen build gets no further fixes.
- Command lists: `roo-cline.allowedCommands` /
  `roo-cline.deniedCommands` are prefix matches; longest match wins,
  deny wins ties; `*` allows everything (docs warn against it).
- Separate opt-ins (off by default) let auto-approve reach files
  outside the workspace and protected files (`.roo/`, `.rooignore`).
- Practical design setting: auto-approve reads; edits only with
  checkpoints on; commands manual or a short allowlist you wrote
  (`npm run dev`, `python3 scripts/check-contrast.py`); MCP manual.

## Checkpoints

- On by default; automatic workspace snapshots at task start and
  before file changes, in a shadow Git repository independent of the
  project's own Git. Git must be installed; nested Git repositories
  can disable the feature.
- Per checkpoint: inspect the diff; restore files only (keep the
  conversation) or files and task together.
- Not a backup, not a substitute for real commits.

## Context: mentions, ignore, indexing, condensing

- `@file`, `@folder`, `@problems` mentions for exact context.
- `.rooignore` keeps files out of the agent's view entirely —
  secrets, build output, huge assets.
- Codebase indexing: semantic search over embeddings (Qdrant) for
  large repos; provider and store configurable.
- Intelligent context condensing: summarises history near the context
  limit (on by default in later versions) so long tasks survive.
  Keep the design plan in a Markdown file — condensing summarises
  conversation, not files.
- Task todo lists track multi-step work inside a task.

## MCP

- Project: `.roo/mcp.json` (committable, project wins on name clash).
  Global: `mcp_settings.json` in extension global storage.
- Both: `mcpServers` object; transports STDIO, Streamable HTTP,
  legacy SSE.
- Per server: `alwaysAllow` (named tools, or `["*"]` for all),
  `disabled`, `disabledTools`, timeouts.
- Audit `alwaysAllow` before trusting a server near production data;
  `.roo/mcp.json` can declare commands, so a write to it is code
  execution.

## Models

Model-agnostic, bring your own key: Anthropic, OpenAI, Google,
Bedrock, Vertex, OpenRouter, local via Ollama/LM Studio, and other
OpenAI-compatible endpoints. Prompt, cost and context usage visible
in the panel. The Roo Code Router (at-cost credits) and Cloud are
gone with the shutdown. API configuration profiles pair with sticky
per-mode models.

## Migration table (verified Nov–Dec 2026 guides)

| Roo Code | Zoo Code | Kilo Code | Cline |
| --- | --- | --- | --- |
| `.roo/rules/*`, `.roo/rules-{mode}/`, `.roorules` | same paths, unchanged | `.kilo/rules/` + `kilo.jsonc` instructions; `.roorules` → `AGENTS.md` | `.clinerules/*.md` or `AGENTS.md` |
| `.roomodes` | same file | copy to `.kilocodemodes`; wizard converts to `.kilo/agent/` files | no equivalent (Plan/Act only) |
| `.roo/mcp.json` | same file | `.kilocode/mcp.json` | re-add in Cline MCP settings |
| `.rooignore` | same file | `.kilocodeignore` | `.clineignore` |
| `AGENTS.md` | read automatically | read automatically | read automatically |
| Skills `.roo/skills/` | same layout | move to shared skills path | `.cline/skills/` (or keep `.agents/skills/`) |
| Settings / API keys | Roo Settings → Export, Zoo → Import | re-enter | re-enter |

Traps: do not rename `.roo/` to `.zoo/` (Zoo reads `.roo/`); Kilo's
short guide `mv .roorules AGENTS.md` overwrites an existing
`AGENTS.md` — merge instead; copying Kilo rules is not enough without
the `kilo.jsonc` instructions entry; global custom modes are not in
project files — recreate or export them. The most portable move:
constraints every tool should obey go in `AGENTS.md`, skills in
`.agents/skills/`.
