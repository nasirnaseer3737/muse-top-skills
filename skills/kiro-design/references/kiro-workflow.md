# Kiro workflow — reference

Verified 2026-12-22 against kiro.dev docs (steering, first-project and
related pages) and 2026 guides that follow the official docs. Kiro ships
changes most weeks; versions, models and prices below are a dated
snapshot, not a promise. Check kiro.dev before quoting any of them.

## What Kiro is

- AWS's agentic development environment. Tagline: "Move beyond AI coding
  to agentic engineering." Built and operated by AWS; no AWS account
  required to use it.
- Surfaces: desktop IDE (built on Code OSS, the open-source base of
  VS Code — settings, themes and Open VSX extensions import), `kiro-cli`
  terminal agent, web app, mobile app, and Kiro Crew (open-source
  always-on agent on your own hardware).
- One agent process — the unified agent harness — sits behind the IDE,
  CLI, web and mobile clients, connected over the open Agent Client
  Protocol (ACP). Steering, hooks, permissions and MCP configured once
  apply on every surface.
- Each turn: assemble context (prompt, history, steering), send to the
  selected model, check every tool call against permission rules, run
  tools, feed results back, compact older history as the window fills.
- Sign-in: GitHub, Google, AWS Builder ID, or AWS IAM Identity Center.
- History: public preview July 2025, general availability with the CLI
  November 2025, IDE 1.0 June 2026, CLI 3.0 November 2026, web GA
  September 2026. Current guides (December 2026) describe IDE 1.7.x and
  CLI 3.10.x.

## Install

- IDE: macOS (Intel and Apple Silicon), Windows 10/11 (x64 or ARM64),
  Linux (Ubuntu 24+, Debian 13+, Fedora 40+, Arch, Mint 22+; x86_64 or
  ARM64) from kiro.dev/downloads.
- CLI: `curl -fsSL https://cli.kiro.dev/install | bash`, then `kiro-cli`
  in the project folder.

## Specs — the core workflow

A spec is a folder `.kiro/specs/<name>/` with three Markdown files,
designed to be version-controlled and committed beside the code:

| File | Holds |
| --- | --- |
| `requirements.md` (or `bugfix.md`) | User stories + acceptance criteria, or bug analysis |
| `design.md` | Technical architecture, diagrams, implementation notes |
| `tasks.md` | Discrete, trackable implementation tasks |

- **Feature specs** build new capabilities, in two variants:
  **Requirements-First** (behaviour first, product-led) and
  **Design-First** (architecture first, requirements derived).
- **Bugfix specs** diagnose and fix a bug while guarding against
  regressions; `bugfix.md` replaces `requirements.md`.
- **Quick Spec** generates all three files in one pass without approval
  stops at each phase — for small, well-understood work.
- Requirements use EARS (Easy Approach to Requirements Syntax):
  `WHEN [condition/event] THE SYSTEM SHALL [expected behaviour]`.
- Start a spec from the **Spec** button in chat or **+** in the Kiro
  panel's Specs section. Review and approve each phase before the next.
- Design mapping: requirements = one action, audience, numbered
  acceptance criteria (widths, contrast, CTA visibility); design =
  register, tokens, section order, component inventory, borrowed
  mechanisms; tasks = one section per task.

## Steering and AGENTS.md

- Workspace steering: `.kiro/steering/` in the project root. Global:
  `~/.kiro/steering/`. Workspace wins on conflict. Shared across all
  Kiro surfaces (global steering is IDE/CLI only).
- Foundation files, generatable from the Kiro panel (**Generate
  Steering Docs**): `product.md` (purpose, users, goals), `tech.md`
  (frameworks, tools, constraints), `structure.md` (file layout, naming,
  architecture). Correct them after generation.
- Inclusion modes, set in front matter:

  | Mode | Loads |
  | --- | --- |
  | `always` (default) | Every interaction |
  | `fileMatch` + `fileMatchPattern` glob | When matching files are in play |
  | `manual` | On `#name` reference in chat or `/name` slash command |
  | `auto` (needs `name` + `description`) | When the request matches the description |

- CLI V1/V2 auto-load only `always` files; CLI V3 supports inclusion
  modes in full. IDE, web and mobile support them.
- `AGENTS.md` is read from the workspace root, subdirectories, and
  `~/.kiro/steering/`; always included, no inclusion modes.
- Custom agents do NOT auto-include steering — add steering files to the
  agent's `resources` explicitly (a glob can include all of them).
- Multi-root workspaces: each root has its own `.kiro/`; specs, steering
  and hooks are listed unified, `always` steering loads regardless of
  root, `fileMatch` steering and file hooks apply within their root.

## Hooks

- JSON files in `.kiro/hooks/` (workspace); CLI V3 also reads
  `~/.kiro/hooks/` (global). Activate when a session starts.
- Two action kinds: a **command** (shell, runs in the project root,
  session context as JSON on stdin — deterministic, can block) and an
  **agent prompt** (injected into the conversation — judgement, not
  proof).
- Triggers include file created/saved/deleted (optionally filtered by a
  path regex, e.g. `PostFileSave` with matcher `\.(ts|tsx)$` running
  `npx eslint --fix`), `PreToolUse` (before a tool runs; can block it),
  `PostToolUse`, prompt submit, session start/end, turn complete
  (`Stop`), and before/after a spec task. Tool hooks can match a whole
  category such as `shell`, `read` or `write`.
- Design uses: `PostFileSave` on stylesheets running contrast/lint
  checks; pre-spec-task prompt restating the brief; `PreToolUse` command
  refusing writes to protected token files.

## Skills, powers, MCP — three ways to extend

- **Skills** (open Agent Skills standard): folder with `SKILL.md`
  (`name` = folder, lowercase/numbers/hyphens, ≤64 chars; `description`
  ≤1,024 chars) plus optional `scripts/`, `references/`, `assets/`.
  Workspace `.kiro/skills/` (IDE, CLI, web) beats global `~/.kiro/skills/`
  (IDE, CLI). Only names + descriptions load at startup; the full body
  loads on match or via `/skill-name`. IDE: **Agent Steering & Skills**
  → **+** → **Import a skill** from a GitHub subfolder or local folder.
- **Powers**: installable bundles for one technology on the Agent
  Plugins format — a `plugin.json` manifest with activation `keywords`,
  optional `skills/` and optional `mcp.json`. Installed per user or
  workspace from a marketplace or GitHub; context and MCP load only
  when relevant.
- **MCP servers**: `.kiro/settings/mcp.json` (workspace) merged with
  `~/.kiro/settings/mcp.json` (user); workspace wins name clashes.
  Local: `command`, `args`, `env`. Remote: `url`, optional `headers`,
  HTTPS (HTTP only for localhost). `disabled` and `autoApprove` fields
  per server; keep `autoApprove` to trusted tools. Secrets as
  `${ENV_VAR}` references, never literal values in a committed file.

## Autonomy, checkpoints, permissions, custom agents

- **Supervised vs Autopilot** (IDE, Settings → Agent → Agent Autonomy):
  Supervised reviews changes as they happen; Autopilot works end to
  end, everything viewable and revertible afterwards.
- **CLI autonomous mode**: `/autonomous on` (CLI 2.31+, October 2026) —
  works through a task without per-command approval, switches to the
  Default agent and turns on the command sandbox (OS-level sandbox for
  agent shell commands, IDE 1.3 / CLI 2.31+).
- **Web autonomous mode**: toggle in the web chat input, off by default;
  clarification, planning, then execution by specialised sub-agents in
  an isolated sandbox, ending in a pull request. Web automations
  (scheduled runs, Pro and above) also end in pull requests.
- **Checkpoints**: automatic snapshot on every prompt; restoring puts
  files and agent context back and discards later chat. Covers only
  files changed by the agent's built-in file tools — manual edits,
  formatter runs, MCP changes and shell edits are not tracked. Sessions
  can be exported, resumed and forked at an earlier turn.
- **Permissions**: capability-based rules checked on every tool call;
  deny beats ask beats allow. Capabilities include `fs_read`,
  `fs_write`, `shell`, `web_fetch`, `web_search`, `mcp`, `subagent`,
  `skill`, `power`, `context`, `diagnostics`, `sandbox_network`, plus
  meta-capabilities `all`, `builtin`, `filesystem`. Rules live in
  `permissions.yaml`; ignore files control what the agent may read.
  Per-project grants are stored outside the repository.
- **Custom agents**: `.kiro/agents/` or `~/.kiro/agents/` — Markdown with
  front matter in the IDE (body = system prompt), JSON in the CLI.
  Package model, prompt, tool set, permissions and context; subagents
  run delegated tasks in parallel or background with their own context.
  A prompt rule alone does not enforce a boundary; pair it with a deny
  permission and an out-of-scope line.

## Models, credits, data use (dated snapshot — check kiro.dev)

- Credit-based plans, no daily/weekly rate limits claimed. As of
  11 December 2026 guides list: Free $0 / 50 credits a month, Pro $20 /
  1,000, Pro+ $40 / 2,000, Pro Max $100 / 5,000, Power $200 / 10,000,
  Teams $20 per seat with pooled credits; extra credits $0.04 each;
  unused plan credits do not roll over.
- Default model selection is **Auto**, a router mixing frontier and
  specialised models (defined as the 1.0x credit baseline); named
  Claude, GPT and open-weight models can be picked. Free tier covers
  open-weight models and a Sonnet-class model with rate limits.
- Data use per the FAQ: content from Free tier and social/Builder ID
  sign-ins may be used to improve the service, with an opt-out; paid
  IAM Identity Center / external IdP content is not. Check sign-in and
  plan before putting client material in.

## Which mechanism for which design job

| Job | Mechanism |
| --- | --- |
| Reviewed plan for one site/redesign | Spec (Requirements-First) |
| Visual bug with regression guard | Bugfix spec |
| Small page, trusted brief | Quick Spec |
| Always-on tokens, type scale, rules | Steering (`always` or `fileMatch` on styles) |
| Design procedure loaded on demand | Skill (this folder) |
| Contrast/lint check on every save | Hook (`PostFileSave` command) |
| Hard boundary (protected files) | Permission deny rule / `PreToolUse` hook |
| Framework expertise + its tools | Power |
| Browser screenshots, external data | MCP server |
| Read-only design reviewer role | Custom agent |
| Hands-off build ending in a PR | Web autonomous mode / Autopilot on a committed tree |

## Older guides — what changed

| Older guide says | Current |
| --- | --- |
| Preview IDE, vibe vs spec chat modes only | IDE 1.x, CLI V3, web, mobile, Crew; one harness over ACP |
| Steering always loads in full | Inclusion modes: always / fileMatch / manual / auto (CLI V3 full) |
| No Agent Skills; powers are the only bundle | Native skills in `.kiro/skills/`; powers on Agent Plugins format |
| Hooks on file events only | File, prompt, tool, session and spec-task events; category matchers |
| Checkpoints as full undo | Agent file-tool edits only; Git remains the real checkpoint |
| Fixed model choice | Auto router default, named models optional, credit meter |
