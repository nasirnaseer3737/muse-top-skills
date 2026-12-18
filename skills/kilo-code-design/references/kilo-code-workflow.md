# Kilo Code workflow — reference

Verified 2026-12-18 against the Kilo documentation as summarised by the
kipt.me Kilo Code guide (following the docs as of 2026-10-26) and the
codetycoon.dev Kilo Code review (README, docs site, pricing page and GitHub
data read 2026-12-12). Kilo changes fast — a `v2` branch is in progress and
the docs mix current and legacy behaviour in places — so check the page
version before following any tutorial, including this file.

## What Kilo Code is

- MIT-licensed open-source coding agent for VS Code, JetBrains IDEs and the
  terminal, plus a hosted Cloud Agent, automated pull-request reviews,
  mobile apps, Slack and a desktop app in beta. Kilo has been acquired by
  Anaconda; the extensions and CLI remain open source.
- One engine everywhere: the Kilo CLI is a fork of OpenCode ("supports the
  same configuration options") and the current VS Code extension is built on
  that CLI. If you know OpenCode, much of Kilo feels familiar.
- Model-agnostic: 500+ models from 60+ providers through the Kilo Gateway at
  exact provider rates with no markup, or bring your own keys (BYOK), or
  local models via Ollama / LM Studio. Models switch mid-task.
- Install: VS Code extension `kilocode.kilo-code` (VS Code 1.84.0+; Open VSX
  for VSCodium/Windsurf; `.vsix` on GitHub Releases; PowerShell on PATH on
  Windows), JetBrains plugin from the Marketplace (IntelliJ IDEA, WebStorm,
  PyCharm, PhpStorm, GoLand, Rider, CLion, RubyMine, DataGrip; no Node.js
  required), CLI via `npm install -g @kilocode/cli`,
  `curl -fsSL https://kilo.ai/cli/install | bash` or
  `brew install Kilo-Org/tap/kilo`. Run `kilo` for the terminal UI,
  `/connect` to set up a provider, `kilo run --auto "..."` headless,
  `kilo serve` for a headless server.

## Current vs legacy — the trap

Kilo started in March 2025 in the Cline → Roo Code family and has changed
shape several times. Two products share the name:

| | Current (2026 rebuild) | Legacy extension |
| --- | --- | --- |
| Engine | Kilo CLI (OpenCode fork), shared across VS Code / JetBrains / CLI / cloud | Roo-derived VS Code extension + JetBrains plugin |
| Status | Stable 7.8.x line (v7.8.40, 2026-11-27); `main` takes bug fixes only, features target a `v2` branch | End of life 2026-07-31, archived `kilocode-legacy` repo |
| Behaviour profiles | **Agents**: code, ask, plan, debug | **Modes**: Code, Architect, Ask, Debug, Orchestrator, Review |
| Custom profiles | Markdown + YAML frontmatter in `.kilo/agents/`, or `agent` key in `kilo.jsonc` | `custom_modes.yaml` / `.kilocodemodes` |
| Config | `kilo.jsonc` (root or `.kilo/kilo.jsonc`) | `.kilocode/` folder, `.kilocode/mcp.json` |
| Approvals | Per-tool `allow` / `ask` / `deny` permissions | Auto-approve categories + command allow/deny prefixes |
| Undo | **Snapshots** in a dedicated Git repo outside the project | Checkpoints (shadow Git) |

Legacy `.kilocodemodes` files are converted on startup and the extension
runs a migration wizard that auto-converts legacy config on first launch.
Back up Roo/legacy settings first, convert, then verify the result against
current docs — Kilo's own manual migration steps still use older names such
as `.kilocodemodes` and `.kilocode/mcp.json`.

## The four agents (plus one deprecated)

| Agent | Access | Design use |
| --- | --- | --- |
| `code` (default) | All tools: `read`, `edit`, `glob`, `grep`, `bash`, `task`, `webfetch`, MCP | Build one section per task |
| `ask` | Read-only; all write operations blocked, read-only commands only (`cat`, `grep`, `git log`, `git diff`) | Cold review — hierarchy, contrast, heading order |
| `plan` | Read-only, except plan files in `.kilo/plans/` | Agree register, section order, tokens, file plan as a committable artifact |
| `debug` | All tools, methodical diagnose-then-fix prompt | Layout bugs — overflow, sticky nav, breakpoint breaks |
| `orchestrator` | Deprecated, scheduled for removal | Do not build on it; code/plan/debug delegate via `task` subagents |

- Switch: agent dropdown, `/agents`, Cmd+. / Ctrl+. in the editor; Tab /
  Shift+Tab in the CLI.
- There is **no built-in Review agent** in the extension or CLI. Review is
  the `code` agent, a custom agent, or the separate Code Reviews product at
  app.kilo.ai (GitHub/GitLab).
- Also built in: inline autocomplete (ghost-text tab completion), git commit
  message generation, voice transcription, browser automation.

## Custom agents — the design agent

- A Markdown file creates an agent: `.kilo/agents/design.md` → agent
  `design`. Frontmatter carries the description, an optional pinned model in
  `provider/model` form, and `mode: primary` (selectable), `subagent`
  (launchable by the `task` tool) or `all`. The Markdown body is the prompt.
- The same definitions can live under the `agent` key in `kilo.jsonc`.
- Organisations on paid plans can ship managed agents; an org-managed agent
  with a built-in's name takes precedence for members.
- Design recipe: a `design` primary agent whose prompt carries the register
  rules and token discipline, pinned to a strong reasoning model, with
  `permission.edit` / `permission.bash` tightened to `ask`; a `design-review`
  subagent modelled on `ask` for cold reads. Commit `.kilo/agents/` so the
  team shares them.

## Subagents, Swarm, Agent Manager — three different things

| Mechanism | Use it for | Workspace | Notes |
| --- | --- | --- | --- |
| `task` subagent | A focused subtask owned by the current agent | **Same directory/worktree as parent — edits are not isolated** | Foreground blocks; `background: true` returns later; nesting only if permissions and subagent depth allow |
| Agent Manager session | Independent or parallel work you supervise | New git worktree, current workspace, or existing managed worktree | VS Code extension panel (Cmd+Shift+M / Ctrl+Shift+M); own transcript, prompt queue, terminal, diff panel vs parent branch, setup scripts, automatic `.env` copy, import from branch/worktree/PR URL; needs a git repo — open the main repo, not a worktree checkout |
| Kilo Swarm | Notes between a main session and its task descendants | One session tree | `board_post` / `board_read` note pad — "stored only", does not wake recipients; separate Agent Manager sessions do not share a board |

Design rule: parallel hero directions or competing section builds go in
Agent Manager **worktrees**. Two background subagents editing the same
stylesheet collide, because a subagent does not create a worktree.

## Permissions — set them, do not inherit them blindly

- Every tool permission is `allow`, `ask` or `deny`; pattern rules apply and
  the last matching rule wins. Keys include `bash`, `read`, `edit`, `glob`,
  `grep`, `task`, `agent_manager`, `skill`, `lsp`, `websearch`, `webfetch`,
  `external_directory`, `doom_loop`. MCP tools use namespaced keys such as
  `github_create_pull_request`; globs like `github_*` work.
- Defaults are permissive: most tools default to `"*": "allow"` for a smooth
  start. Prompts appear for reading `.env` / `*.env.*` (`*.env.example` is
  allowed), for `external_directory` access outside the project, and for
  `doom_loop`. In VS Code an edit is **not** gated by default (unlike Cline);
  the JetBrains plugin prompts for edits by default. Shell commands outside
  a read-only list ask first.
- Project `kilo.jsonc` is cached when the workspace first loads — reload the
  window or start a new CLI session for a changed permission to apply.
- The shield button in the prompt controls toggles runtime auto-approve and
  syncs across sidebar, Kilo tabs and Agent Manager. At a prompt you can Run,
  Deny, or Reject with feedback that goes back to the agent. Clicking
  **Approve Always** saves an allow rule — keep wildcards for trusted servers
  only.
- **Doom loop protection:** when the agent repeats a failing action without
  progress, Kilo pauses and asks (`doom_loop` defaults to `ask`). `deny`
  blocks recovery entirely; `allow` lets loops burn requests. Leave it on
  `ask` — it is a cost guard as much as a safety one.
- `kilo run --auto "..."` auto-approves every permission prompt unless a rule
  explicitly denies it, shell commands included. Trusted environments, clean
  worktree, explicit `deny` rules for destructive commands — or do not use it.

## Snapshots (the old checkpoints)

- Controlled by `"snapshot": true` in `kilo.jsonc`, enabled by default.
- File state is saved at model-call boundaries into a dedicated snapshot Git
  repository stored outside your project (`~/.local/share/kilo/snapshot/` in
  current builds), so the project's `.git` history is not modified and
  restoring creates no commits. Revert from chat via the diff badges.
- Snapshots are a safety net, not a backup and not a substitute for real
  commits.

## Rules, AGENTS.md, skills, commands — file map

| Thing | Where | Behaviour |
| --- | --- | --- |
| Project config | `kilo.jsonc` at repo root or `.kilo/kilo.jsonc` (the `.kilo/` one wins) | Holds `instructions`, `permission`, `mcp`, `agent`, `skills.paths`/`skills.urls`, `snapshot` |
| Global config | `~/.config/kilo/kilo.jsonc` | Same keys; global instructions load first, project wins on conflict |
| Rules | Files listed in the `instructions` key, e.g. `".kilo/rules/*.md"` | Always loaded, every task — short constraints only |
| Legacy rules | `.kilocode/rules/` | Still read for backward compatibility; docs recommend moving to `kilo.jsonc` |
| AGENTS.md | Uppercase `AGENTS.md` (or `AGENT.md`) at project root; nested files load dynamically when that folder is read | Auto-loaded, cannot be switched off alone; changes apply to new tasks |
| Skills (project) | `.kilo/skills/<name>/SKILL.md`, plus `.agents/skills/` always | Metadata at startup, body on match; also a slash command; `/reload` picks up edits |
| Skills (global) | `~/.kilo/skills/`, plus `~/.agents/skills/` always | Project skill overrides a global one with the same name |
| Skills (Claude compat) | `.claude/skills/`, `~/.claude/skills/` | Only with Claude Code Compatibility turned on |
| Custom agents | `.kilo/agents/<name>.md` or `agent` key in `kilo.jsonc` | See above |
| Plans | `.kilo/plans/` | The only place the Plan agent may write |
| Ignore file | `.kilocodeignore` | Keeps paths out of the agent's view; pair with permission `deny` rules |

Skill format is the open Agent Skills standard: `name` up to 64 lowercase
letters/numbers/hyphens matching the folder, `description` up to 1,024
characters saying what it does and when to use it. Because Kilo always reads
`.agents/skills/`, skills written for Codex work in Kilo unchanged.

## MCP

- Servers live under the `mcp` key in `kilo.jsonc` — not `mcpServers`:
  local servers use `"type": "local"` with a `command` array, remote servers
  `"type": "remote"` with a `url`, each with `"enabled": true`.
- Same permission system as built-in tools, namespaced keys, globs allowed.
- Every enabled server adds its tool definitions to every request — disabling
  unused servers significantly shrinks the system prompt and the bill.
- Curated servers, agents, skills and plugins install from the Kilo
  Marketplace. Treat any config that declares a local MCP command as code
  execution: audit before trusting it near production data.

## Context, indexing, memory

- `/compact` (searchable as `smol` or `condense`) summarises history near the
  context limit; auto-compaction is a Settings toggle. A condensed summary
  is not the plan — keep the design plan in `.kilo/plans/`.
- Codebase indexing is **off by default**. Enabling it (globally or per
  project) parses code with Tree-sitter, embeds it into LanceDB or Qdrant and
  exposes a `semantic_search` tool. It needs an embedding provider, and
  configuring the provider alone does not start indexing — one of the two
  toggles must be on.
- Session history/search and a memory feature exist; check the memory docs
  for what is stored and where before relying on it for sensitive projects.

## Models and what you pay

Three separate costs: platform plan, inference, cloud compute.

| Item | Price (Oct–Dec 2026 docs) |
| --- | --- |
| Free & Open Source | $0 — VS Code, JetBrains, CLI; usage billed separately |
| Kilo Gateway | Pay-as-you-go, exact provider rates, no markup; 5% payment-processing fee on credit purchases |
| Kilo Pass | From $19/month, monthly credits with up to 50% bonus credits |
| Teams | $15/user/month — analytics, shared agents, centralised billing, shared BYOK; **no credits included** |
| Enterprise | Custom — SSO, OIDC, SCIM, audit logs, model/provider limits |
| BYOK | Your own Anthropic/OpenAI/Google/Azure/Bedrock keys, billed $0 by Kilo (Claude Pro/Max subscriptions do not qualify; API organisations only) |
| Local | Ollama / LM Studio, $0 |
| Auto Free | Free models, 200 requests/hour rate limit (HTTP 429 beyond) — **may route prompts to providers that log them**; never for personal/confidential code |

- **Auto Model** tiers: `kilo-auto/frontier` (maximum capability),
  `kilo-auto/efficient` (cheapest model proven accurate enough, routed by
  difficulty), `kilo-auto/free` (rotates free models). Kilo's advice: start
  Efficient, switch to Frontier for architecture and hard debugging. The
  model behind a tier changes server-side — results cannot be pinned to a
  tier name; current assignments live at kilo.ai/models.
- Cost controls: per-request cost estimates in chat history, doom-loop
  protection, per-tool approvals, individual accounts stopping at zero
  balance, org per-user daily spend limits (reset midnight UTC), spend
  alerts.

## Cloud Agent — a meter, not a server

- Runs Kilo in a browser against a GitHub/GitLab/Bitbucket repo in an
  isolated Linux container (Node.js, git, `gh`, `glab` preinstalled; Python
  via `apt`). Each worktree clones the repo, branches, runs startup commands,
  injects env vars; optional auto-commit/push after each message.
- Compute billed per second while awake: Docker/Small $0.60/hr, Standard
  $1.20/hr; balance must hold at least $5 to launch. Inference charged
  separately from the same balance; BYOK still pays compute.
- Containers are ephemeral: spin down after inactivity, inactive sessions
  deleted after 7 days in beta. Drive it from the terminal with
  `kilo cloud start --prompt "..." --repo owner/repo`.
- `kilo console` (browser interface) is deprecated; use the TUI, extensions
  or config files.

## Migration table — Roo Code / legacy Kilo → current Kilo

| From | To |
| --- | --- |
| Roo Architect mode / legacy Architect | `plan` agent (writes only `.kilo/plans/`) |
| Roo Code mode / legacy Code | `code` agent |
| Roo Ask / Debug modes | `ask` / `debug` agents |
| Roo Orchestrator | Deprecated — `task` subagents from code/plan/debug |
| `.roomodes` custom modes / `.kilocodemodes` | `.kilo/agents/<name>.md` or `agent` key in `kilo.jsonc` (legacy files auto-convert on startup) |
| `.roo/rules/`, `.roorules` | `AGENTS.md` + files listed in `instructions` in `kilo.jsonc` (`.kilo/rules/*.md`) |
| `.roo/skills/` | `.kilo/skills/` or `.agents/skills/` — same SKILL.md format |
| `.roo/mcp.json` (`mcpServers`) | `mcp` key in `kilo.jsonc` (`type: local/remote`) |
| Auto-approve categories + command prefixes | Per-tool `permission` allow/ask/deny with pattern rules |
| Checkpoints | Snapshots (`"snapshot": true`) |
| `.rooignore` | `.kilocodeignore` + permission `deny` rules |

API keys rarely carry over in any of these moves — budget re-entering them,
and never commit keys to `kilo.jsonc`, rules, agents or skills.
