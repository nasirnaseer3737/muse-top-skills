# Cline workflow — verified 2026-12-16

Sources: docs.cline.bot (Skills, Auto Approve & YOLO Mode, Checkpoints, IDE
guide, CLI Reference, TUI), cline.bot blog (3.48.0 Skills), and 2026 Cline
guides (kipt.me, agentscamp.com, agentdex.app) checked 2026-12-16. Cline
moves fast — re-verify paths and defaults before relying on them.

## What Cline is

- Open-source (Apache-2.0) AI coding agent from Cline Bot Inc. One agent
  core, five surfaces: VS Code extension (`saoudrizwan.claude-dev`, also
  installs in Cursor, Windsurf, VSCodium, Antigravity), JetBrains plugin,
  terminal CLI (`npm i -g cline`, Node 20+, 22 recommended), desktop app
  (macOS/Windows), and an SDK (`@cline/sdk`).
- Bring your own model: Anthropic, OpenAI, Google, DeepSeek, OpenRouter,
  AWS Bedrock, Google Vertex, or local models via Ollama, LM Studio and
  Atomic Chat. Provider keys are stored in Cline's settings
  (`~/.cline/data/settings/providers.json` for the CLI), never in the repo.
- It reads the workspace, edits files as reviewable diffs, runs terminal
  commands, watches linter/compiler errors and fixes them, and calls MCP
  tools. It is an agent, not inline autocomplete.

## Plan and Act modes

- **Plan mode** reads files, runs searches and discusses strategy. It cannot
  modify files or execute commands. Its deliverable is a concrete plan:
  affected files, exact changes, assumptions, verification steps.
- **Act mode** keeps the whole planning conversation and executes: edits,
  commands, browser and MCP calls, each behind approval unless auto-approved.
- "Use different models for Plan and Act" (settings) routes a stronger
  reasoning model to planning and a faster one to implementation.
- In the TUI, Tab toggles Plan/Act; Shift+Tab toggles auto-approve all.
  The status area shows model, context usage, cost, workspace/branch, git
  diff stats, Plan/Act state and auto-approve state — check it before
  pressing enter.
- Design loop: Plan (register, section order, file scope) → push back →
  Act one section at a time → verify in a browser.

## Approval, auto-approve and YOLO

- In the IDE, every file creation, edit and terminal command requires
  explicit approval by default. Approve/Reject buttons sit under each
  proposed change.
- Auto Approve is evaluated per tool call, by category: Read project files,
  Read all files (needs the base toggle), Edit project files, Execute safe
  commands, Use the browser, Use MCP servers, Enable notifications
  (approval needed; auto-approved command running 30s).
- There is no fixed command allowlist: the model marks each command with a
  `requires_approval` flag. Treat "safe" as a judgement, not a guarantee.
- Recommended ramp: enable Read project files first; leave edits, commands,
  browser and MCP off until a specific reason; enable edits only with
  checkpoints on.
- **YOLO mode** (Settings → Features) auto-approves everything: all file
  operations anywhere, all terminal commands including destructive ones,
  browser actions, MCP tools and Plan-to-Act transitions. No confirmation
  dialogs. Cline's own docs call it dangerous.
- **CLI default differs:** `--auto-approve` defaults to `true`; a prompt run
  starts in yolo mode. `--auto-approve false` runs in Act mode with
  approvals. In ACP mode the default is `false`. The CLI has no shell
  allow/deny list; block commands with a `PreToolUse` hook if needed.
- Scripted design audits (contrast, SEO) are fine headless with `--json`;
  keep `--auto-approve false` and a clean tree for anything that edits.

## Checkpoints

- Enabled by default (Settings → Feature Settings → Enable Checkpoints).
- After each tool use, Cline commits the current workspace state to a shadow
  Git repository, separate from the project's real history. Untracked files
  are captured too. Real commits, branches and history are untouched.
- Each checkpoint in the conversation has **Compare** (diff view of what
  changed) and **Restore** with three options:
  - Restore Files — revert files, keep the conversation.
  - Restore Task Only — delete messages after this point, keep the code.
  - Restore Files & Task — revert both; start over from a known good state.
- Message editing integrates: edit an earlier message, choose "Restore All",
  and files rewind to that checkpoint before the edited message resubmits.
- Checkpoints make cautious auto-approve practical. They are not Git and do
  not replace committing verified work.

## Rules, skills, workflows

Three customisation surfaces, three jobs:

| Surface | Loaded | Lives in | Use for |
| --- | --- | --- | --- |
| Rules | Every task | `.clinerules/` or `.cline/rules/` (workspace), `~/Documents/Cline/Rules` or `~/.cline/rules` (global) | Short permanent constraints: tokens, never-dos, commands |
| Skills | When description matches, or `/name` | `.cline/skills/` (recommended), `.clinerules/skills/`, `.claude/skills/`; global `~/.cline/skills/` | Longer procedures like this design workflow |
| Workflows | When invoked by name | workflow files managed in the panel / `cline config workflows` | Repeatable prompt sequences, e.g. a responsive-check pass |

- Rules are Markdown, one topic per file, committed with the repo. Cline
  also reads `AGENTS.md` (and `~/.agents/AGENTS.md`), `.cursorrules` and
  `.windsurfrules`. Workspace rules win on conflict. Toggle individual
  rules in the Rules panel (scale icon, left of the model selector).
  Conditional rules can activate only for matching file paths.
- Skills follow the Agent Skills standard with progressive loading:
  metadata (~100 tokens per skill) always, `SKILL.md` body (aim under
  5,000 tokens) when triggered via the `skills` tool, bundled files only as
  needed. `name` must exactly match the folder; `description` max 1,024
  characters and says what + when. Manage from the Skills tab of the same
  panel; each skill has an enable/disable toggle. "New skill…" scaffolds a
  folder; manual creation in the paths above is detected automatically.
  Some config references also list `.agents/skills/`; the skills docs page
  lists the three project paths above, so prefer `.cline/skills/`.
- `/newrule` creates a rule from chat. Custom instructions (global settings)
  apply across all projects; rules are the project-specific, shareable form.

## Context: mentions, Memory Bank, task hygiene

- `@` mentions attach exact files, folders and problems. Mention the token
  file and the component to match instead of pasting code.
- Images in chat give a vision-capable model the actual layout — a
  screenshot of the broken mobile hero beats a paragraph about it.
- `/newtask` starts a fresh task with distilled context; `/smol` (TUI:
  `/compact`) compresses history; `/deep-planning` investigates before
  planning; `/undo` in the CLI rolls back.
- Memory Bank: Cline does not remember past sessions alone. The documented
  pattern keeps Markdown in `memory-bank/` (project brief, product context,
  active context, system patterns, tech context, progress), loaded via a
  rule such as `.clinerules/memory-bank.md`. "update memory bank" triggers
  a full review. Worth it for multi-week redesigns, overkill for one page.

## MCP

- IDE: MCP Servers icon at the top of the panel → Configure tab →
  Configure MCP Servers (JSON), or Remote Servers for hosted ones. Browse
  the MCP Marketplace before hand-writing entries.
- CLI: `cline mcp` lists/adds/edits/disables/authorizes/deletes;
  `cline mcp add <name> --yes -- <command>` for local servers,
  `cline mcp add <name> <url> --transport http --yes` for remote.
- Config: `~/.cline/data/settings/cline_mcp_settings.json`
  (`CLINE_MCP_SETTINGS_PATH` overrides). Local servers use `command` +
  `args`; remote servers use a URL. MCP use is its own auto-approve
  category — keep it manual until a server is trusted.
- Name the server in the prompt ("use the design-system MCP for tokens") so
  Cline reaches for it instead of guessing.

## CLI and TUI notes

- `cline config <target>` prints one part of the configuration —
  `workflows`, `rules`, `skills`, `agents`, `plugins`, `hooks`, `mcp`,
  `tools` — with `--json` for scripts. Config lists every location Cline
  reads; use it to confirm a skill or rule was actually picked up.
- Useful flags: `--json` (machine-readable output), `--config <path>`
  (default `~/.cline`), `--thinking none|low|medium|high|xhigh`,
  `--retries <count>` (default 3), `--hooks-dir <path>`.
- TUI commands: `/settings`, `/model`, `/account`, `/mcp`, `/compact`,
  `/undo`, `/clear`, `/history`, `/help`, `/quit`. Ctrl+C aborts a turn.
- Hooks and plugins in the workspace `.cline/` and `.clinerules/` folders
  run in CLI/CI contexts — read them before running Cline on an untrusted
  checkout, especially with auto-approve on.

## File map for design work

```text
<workspace>/
  .cline/skills/cline-design/     this skill (SKILL.md + references + scripts)
  .clinerules/                    always-on design constraints, one topic per file
  memory-bank/                    optional, long projects only
  index.html, styles.css          the real page — judged in a browser
~/.cline/skills/                  global skills
~/.cline/data/settings/           provider + MCP settings (never committed)
```
