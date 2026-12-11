# Windsurf / Devin Desktop workflow reference

Facts verified 2026-12-11 against the Devin Desktop documentation as
summarised by kipt.me's Windsurf guide (published 2026-10-26, crawled
2026-12-11), docs.spicrawl.com's Windsurf page, and agentskills.codes'
agent-config comparison (checked against vendor docs 2026-11-25).
Re-check paths before relying on them — this product renamed itself
once already.

## 1. What happened to Windsurf

| Date | Change |
| --- | --- |
| July 2025 | Cognition (the Devin company) acquires Windsurf (Codeium). |
| Jan 2026 | Agent Skills added for Cascade (Wave 13 era). |
| 2 June 2026 | v3.0.12: **Windsurf is renamed Devin Desktop.** Same IDE, editor, extensions and keybindings; settings port automatically; `windsurf.com` redirects to `devin.ai/desktop`; `docs.windsurf.com` redirects to `docs.devin.ai/desktop`. Legacy plans keep working. |
| Mid-2026 | Workflows deprecated in favour of skills (from v3.6.22). |
| 8 Sep 2026 | v3.9.19: **Cascade is removed.** Devin Local becomes the only built-in agent. Cascade memories, workflows, App Deploys and Arena Mode do not carry over. |

What replaced what:

| Windsurf era | Now |
| --- | --- |
| Cascade agent | Devin Local (shares its harness with Devin CLI; Cognition claims up to ~30% fewer tokens per task) |
| Cascade memories (auto-generated, workspace-scoped) | Not supported — migrate to skills/rules with the Cascade Migration Wizard |
| `.windsurf/workflows/*.md` (`/workflow-name`) | Skills (`/skill-name`); workflows deprecated |
| `.windsurf/rules/*.md`, `.windsurfrules` | Still read; `.devin/rules/*.md` preferred, `.devin/` wins on conflict |
| `~/.codeium/windsurf/memories/global_rules.md` (6,000 chars) | `~/.config/devin/AGENTS.md` |
| `surf` / `windsurf` command | `devin-desktop` (legacy binaries still ship) |
| Windsurf for JetBrains | Maintenance mode; Cognition recommends Devin over ACP |

Design consequence: any tutorial, rule file or memory written for
Cascade before September 2026 is stale. Search the repo for
`.windsurf/`, `.windsurfrules` and `global_rules.md` before starting
design work in an old project, and migrate deliberately.

## 2. The editor surface

Devin Desktop is a VS Code-based editor. The pieces that matter for
design work:

- **Tab (Supercomplete)** — context-aware diff suggestions while you
  type: multi-line additions/deletions near the cursor, Tab to Jump
  (predicts the next cursor location), Tab to Import (adds a missing
  import). Runs on Cognition's in-house model. Use it for hand-tuning
  CSS values, not for building sections.
- **Inline edits** — select code, describe the change, review the diff.
- **Agent Command Center** — a board of every agent session, local and
  cloud, side by side. This is where parallel design directions live.
- **Models** — Cognition's SWE-2 (SWE-1.6 on the free tier) alongside
  Claude, GPT and Gemini models; "Fusion" pairs a frontier lead model
  with a cheaper sidekick. Model choice changes layout taste — pin the
  model in the project notes if a design depends on it.
- **Settings import** — VS Code or Cursor settings, keybindings and
  extensions import during onboarding, so an existing design setup
  (formatters, CSS tooling) carries over.

## 3. Devin Local modes — the design loop

| Mode | Writes? | Use it for |
| --- | --- | --- |
| **Ask** | No — search/read only | "Where are the colour tokens?" "Which component renders the pricing cards?" Exploring an inherited site before touching it. |
| **Plan** | Plan file only (`~/.devin/plans/`) | Anything bigger than one section. Read-only research, then an editable markdown plan: section order, register, tokens, files to change. Edit the plan, then approve. The word `megaplan` in the prompt triggers a deeper planning pass. |
| **Normal** | Yes, with approvals | Building. One section per prompt; review each diff; run the checks in the terminal. |

The loop that works: Ask to understand → Plan to decide → Normal to
build one section → look at it in a real browser → repeat. Skipping
Plan on a redesign is how the agent rebuilds the wrong page quickly.

**Subagents** run in the foreground or background with their own
conversation; custom ones are markdown files. Good design uses:
an accessibility auditor (alt text, heading order, focus states), a
contrast checker across every text/background pair, a copy reviewer
that only flags unclear promises. Keep the main session for building.

**Worktrees:** a session can run in a git worktree and Merge brings
the changes back. Two registers, two worktrees, one browser comparison
— the cheapest honest way to choose a direction.

**Third-party agents:** through the Agent Client Protocol (ACP) the
editor can also host Codex CLI, Claude Agent, OpenCode, Junie and
Gemini CLI, billed by their own providers. Skills in `.agents/skills/`
are read by several of them, so one skill folder serves the board.

## 4. File map — rules, skills, MCP

### Rules (always-on or scoped constraints)

Devin Local reads the same rules as Devin CLI. `AGENTS.md` is the
recommended project file.

| File | Scope | Notes |
| --- | --- | --- |
| `AGENTS.md` (repo root) | Always on | The recommended home for brief, tokens, never-do list. Subfolder `AGENTS.md` scopes to that folder. |
| `AGENT.md`, `AGENTS.local.md` | Project / local | Also read; `.local` for personal overrides. |
| `.devin/rules/*.md` | Scoped | Preferred folder. Frontmatter `trigger:` — see below. 12,000 characters max per file. |
| `.windsurf/rules/*.md` | Scoped (legacy) | Still read; `.devin/` wins when both exist. Same 12,000-char limit. |
| `.windsurfrules` | Project (legacy) | Still read. |
| `CLAUDE.md`, `.cursor/rules/*.mdc` | Project | Read for cross-tool repos — one instruction set, several editors. |
| `~/.config/devin/AGENTS.md` | Global | Your personal defaults across projects (replaces `global_rules.md`). |

Rule triggers (`.devin/rules/*.md` frontmatter):

```markdown
---
trigger: model_decision
description: Design tokens and layout rules for marketing pages
---
# Design system
Accent is --color-accent only. Section padding 96px desktop / 56px mobile.
Never hard-code a colour in a component class.
```

- `always_on` — in every prompt. Keep these few and short; they cost
  context on every turn.
- `model_decision` — only the `description` sits in the prompt; the
  agent reads the file when the task matches. The right default for a
  design-system rule.
- `glob` — loads when matching files are in play (e.g. `**/*.css`).
- `manual` / `agent` — invoked explicitly or by the agent's judgement.

Routing rule of thumb: a **procedure** (steps for a kind of task) is a
skill; a **constraint** (standing guidance) is a rule; a **hard
requirement** (must never happen) is a permission, not prose.

### Skills (on-demand procedures)

| Scope | Folders read |
| --- | --- |
| Project | `.devin/skills/`, `.agents/skills/`, `.windsurf/skills/` (legacy) |
| Global | `~/.config/devin/skills/`, `~/.agents/skills/` |

- Format: the open Agent Skills standard — a folder with `SKILL.md`,
  YAML frontmatter (`name` = folder name, lowercase/hyphens;
  `description` = what + when, ≤1024 chars), optional `references/`
  and `scripts/`. Spec: agentskills.io.
- Invocation: `/skill-name`, or the agent picks it when the description
  matches. `triggers: [user]` in frontmatter stops the agent starting
  it on its own — use that for skills with side effects.
- Progressive disclosure: only name + description load up front; the
  full file loads on invocation. That is why the description must be
  written in the words a user would actually type.
- `.agents/skills/` is the cross-tool folder: Codex, Cursor, VS Code,
  Gemini CLI, AntiGravity and Devin Desktop all read it, and
  third-party installers (`npx skills add ...`) target it.

### MCP (outside tools and data)

Servers sit under an `mcpServers` key (`command`, `args`, `env` for
local servers):

| Scope | File |
| --- | --- |
| Project, shared in Git | `.devin/mcp_config.json` |
| Local overrides + tokens, gitignored | `.devin/mcp_config.local.json` |
| User | `~/.config/devin/mcp_config.json` |

In Normal mode, an MCP tool call with no matching allow rule asks for
approval; an expired OAuth login shows "Needs auth". Design uses:
component-library lookup (e.g. shadcn), browser/screenshot checks,
CMS content. Tokens never go in the shared file.

### Ignore files

`.devinignore` (legacy `.codeiumignore`) excludes paths from agent
context — generated assets, vendored themes, huge media folders.
Excluding noise is a design-quality move: the agent stops copying
styles from files that are not part of the design system.

## 5. Permissions and sandboxing

Devin Local runs with OS-level sandboxing for files and network, plus
deny / ask / allow rules over file reads and writes, commands, HTTP
fetches and MCP tools. **Deny wins** over allow.

For design work, set the guardrails before the first prompt:

- Deny writes outside the project folder; ask before network fetches.
- Deny edits to the live theme/production folder if the repo contains
  one — work on the redesign in its own folder or worktree.
- Allow the read-only checks you run constantly (contrast script,
  local server, linters) so approvals stay meaningful.
- A rule saying "never touch X" is context the model weighs; a deny
  permission is enforced. Non-negotiables belong in permissions.

## 6. Migrating a Cascade-era project

1. Open the command palette → **Devin: Open Cascade Migration Wizard**.
2. It converts Cascade memories and `.windsurf/workflows/` into skills
   and rules. Review every generated file — auto-converted memories
   often contain stale facts (old prices, old brand colours).
3. Move `.windsurf/rules/` content into `.devin/rules/` (or fold the
   always-on parts into `AGENTS.md`), then delete the legacy copies so
   the two cannot drift.
4. Move skills to `.agents/skills/` if other agents share the repo,
   or `.devin/skills/` if Devin-only.
5. Check `mcp_config.json` location: project config now lives in
   `.devin/`, user config in `~/.config/devin/`.
6. Re-run one known design task and compare the result with the
   pre-migration behaviour before trusting the setup.

## 7. Design session checklist

- [ ] Brief in `AGENTS.md`: one action, audience, register, tokens.
- [ ] Design-system rule in `.devin/rules/` with `trigger: model_decision`.
- [ ] This skill installed in `.devin/skills/` or `.agents/skills/`.
- [ ] Plan mode first for anything bigger than one section.
- [ ] One section per Normal-mode prompt; diff reviewed each time.
- [ ] Contrast script run for every text/background pair.
- [ ] Three widths checked in a real browser: 390 / 768 / 1440.
- [ ] Worktree used for any direction you might throw away.
- [ ] No tokens in shared MCP config; no legacy `.windsurf/` copies left.

## Sources

- kipt.me — "Windsurf AI in 2026: what it is now and how it works"
  (published 2026-10-26; rename, Cascade removal, modes, rules/skills
  paths, MCP locations, pricing — summarised from docs.devin.ai).
- docs.spicrawl.com — "Windsurf (Devin Desktop)" setup page (skills
  folders, rule triggers, 12,000-char limit).
- agentskills.codes — "AGENTS.md vs CLAUDE.md vs SKILL.md vs Cursor
  Rules" (checked against vendor docs 2026-11-25; who reads which file).
- productbuilder.net — agent config files compared (`.devin/` layout,
  legacy names still read, Cascade labelled legacy).
