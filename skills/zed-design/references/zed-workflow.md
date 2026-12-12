# Zed workflow — verified 2026-12-12

Zed is the open-source, Rust-built, GPU-accelerated editor from Zed
Industries (the former Atom team). Zed 1.0 shipped 29 April 2026; it runs
on macOS, Windows and Linux, ships weekly, and has real-time
collaboration (shared projects, following, voice) built in rather than
bolted on. AI is three surfaces: the **Agent Panel**, the **Inline
Assistant** (edit-in-place on a selection) and **Edit Prediction**
(ghost-text completions, default model Zeta, Zed's own open edit model).

## Three ways to run an agent — know which one you are in

| Path | What it is | Who owns models, tools, instructions |
| --- | --- | --- |
| Zed Agent | Zed's native agent in the Agent Panel | Zed: providers, Agent Profiles, tool permissions, skills, instructions, MCP |
| External Agents | Claude, Codex, Gemini CLI, OpenCode, Copilot, Cursor, Pi and others via the Agent Client Protocol (ACP) | The agent itself — its own sign-in, billing and config |
| Terminal Threads | A CLI/TUI running in a terminal-backed thread | The CLI, exactly as in a plain terminal |

Settings do not cross paths: Zed Agent profiles, permissions, skills and
MCP do not configure an External Agent, and an API key set up for the
Zed Agent does not sign Claude or Codex in. When a design instruction
seems ignored, first check which agent the thread is actually running.

## Agent Panel

- Open with `agent: new thread` in the Command Palette or the sparkle
  icon in the status bar.
- **Context with `@`:** mention files, directories, symbols, past
  threads, skills, diagnostics, branch diffs or URLs. Images can be
  dragged in — drop a reference screenshot into the thread instead of
  describing it.
- **Parallel threads:** run two design directions as separate threads
  and compare the diffs; each thread shows its token count, so context
  cost is visible.
- **Review UI:** agent edits arrive as diffs you accept or reject per
  change. Never accept a whole redesign unseen.

## Agent Profiles and tool permissions

Built-in profiles decide which tools the Zed Agent may use:

- **Write** — read, edit, run terminal commands, MCP tools.
- **Ask** — read-only: questions about the codebase, no edits.
- **Minimal** — no project tools.

Whether a call runs without asking is separate: `agent.tool_permissions`
in `settings.json` holds regex rules that always allow (e.g. a test
command), always confirm (e.g. `sudo`), or block. For design work:
Ask to explore, Write to build, and keep publish/deploy commands on
always-confirm.

## Instructions — one project file wins

Always-on context comes from a personal file plus ONE project file:

- Personal: `~/.config/zed/AGENTS.md` (Windows: `%APPDATA%\Zed\AGENTS.md`)
  — applies to every project.
- Project: Zed reads only the FIRST match in this order:
  `.rules`, `.cursorrules`, `.windsurfrules`, `.clinerules`,
  `.github/copilot-instructions.md`, `AGENT.md`, `AGENTS.md`,
  `CLAUDE.md`, `GEMINI.md`.

The trap: a repo containing both `.cursorrules` and `AGENTS.md` gives
the Zed Agent the `.cursorrules` file, silently. Keep exactly one
instruction file per repo — `AGENTS.md` is the portable choice — and
delete or merge the rest. Project instructions override personal ones
on conflict. Instructions load into every thread, so keep them short:
stack, tokens, never-do list. Procedures belong in skills.

## Skills

- A skill is a folder with `SKILL.md` (YAML frontmatter: `name` —
  lowercase, numbers, hyphens, max 64 chars, must match the folder —
  and `description`, 1–1024 chars, what it does + when to use it).
  Invalid frontmatter is rejected outright, not loaded with a warning.
- Locations: global `~/.agents/skills/<name>/SKILL.md`; project-local
  `<worktree>/.agents/skills/<name>/SKILL.md`. Project beats global on
  a name clash. Only immediate children of the skills root are scanned.
- Project-local skills load only from **trusted** worktrees (Restricted
  Mode until you grant trust).
- The agent sees the catalog (name + description) and loads a skill on
  demand; loading prompts for permission unless a per-skill default is
  set in Tool Permissions. Invoke manually with `/zed-design` or an
  `@skill` mention.
- `disable-model-invocation: true` in frontmatter keeps a skill
  slash-command-only.
- Since Zed v1.4 the old Rules Library is gone: always-on rules became
  Instructions, on-demand rules became Skills (migrated to
  `~/.agents/skills/`, non-default ones with
  `disable-model-invocation: true`).
- Built-in `/create-skill` walks through authoring; the Skills Manager
  opens with `cmd-alt-l` / `ctrl-alt-l` or Settings → AI → Skills.
  **Copy Share Link** produces a self-contained `zed://skill` link that
  embeds the whole `SKILL.md` — a teammate can install without a repo.

## External Agents and ACP

The Agent Client Protocol (ACP, launched by Zed in August 2025, now
maintained with JetBrains) is the editor-to-agent wire protocol —
JSON-RPC over stdio, sessions and turns, file/terminal access through
the protocol. It stacks with MCP, which is agent-to-tools.

- Install from the **ACP Registry**: `zed: acp registry`, or Agent
  Settings → External Agents → Add Agent → Install from Registry.
  Custom agents go under `agent_servers` in `settings.json`.
- Common agents: Claude, Codex, Gemini CLI, OpenCode, Copilot, Cursor,
  Pi. Each owns its authentication and billing; Zed charges nothing for
  them and its data-retention terms cover only Zed-hosted models.
- An External Agent reads its own instruction files (Claude reads
  `CLAUDE.md`, Codex reads `AGENTS.md`) — another reason to keep one
  canonical `AGENTS.md` and let every agent find the same brief.

## MCP — called context servers

- MCP servers live under the top-level `context_servers` key in
  `~/.config/zed/settings.json` (project overrides in
  `.zed/settings.json`): `command` + `args` (+ `env`) for a local stdio
  server, `url` for a remote one (OAuth prompt if no Authorization
  header). Or Settings → AI → MCP Servers → Add Server; a green dot
  means running.
- Zed supports MCP tools and prompts. A design-system or component
  lookup server belongs here; name the habit in `AGENTS.md` ("before
  writing UI, look the component up") so the agent actually calls it.
- Never commit tokens: keep secrets in user settings, not the project's
  `.zed/settings.json`.

## Inline Assistant and Edit Prediction

- **Inline Assistant:** select code, invoke, describe the change — the
  right tool for one CSS rule, one spacing value, one hover state.
  Multi-file or multi-section work belongs in the Agent Panel.
- **Edit Prediction:** ghost text as you type, Tab to accept, default
  provider Zeta (alternatives include GitHub Copilot and local models),
  selected under `edit_predictions.provider` in `settings.json`. Good
  for refining values by hand; it is not a design tool.
- `"disable_ai": true` in `settings.json` turns all of it off.

## Collaboration and Git

- Shared projects let a teammate follow your cursor and edit live —
  useful for a design review inside the editor, with the browser open
  beside it.
- Built-in Git panel (with AI commit messages), terminal, debugger,
  task runner and language servers. Commit before a redesign; review
  the agent's diff in the Git panel before committing it.

## File map

| File | Scope | Purpose |
| --- | --- | --- |
| `AGENTS.md` (repo root) | project | Always-on brief: action, audience, register, tokens, never-dos |
| `~/.config/zed/AGENTS.md` | user | Personal always-on instructions |
| `.agents/skills/zed-design/SKILL.md` | project | This skill, shared with the team via Git |
| `~/.agents/skills/zed-design/SKILL.md` | user | This skill, every project |
| `~/.config/zed/settings.json` | user | `context_servers` (MCP), `agent_servers` (ACP), `agent.tool_permissions`, `edit_predictions` |
| `.zed/settings.json` | project | Project editor/agent settings — no tokens |
| `.zed/tasks.json` | project | Tasks, e.g. serve the site for visual checks |

Sources checked 2026-12-12: Zed docs (Skills, External Agents,
Instructions, MCP, Agent Panel) via zed.dev, Zed AI guides
(kipt.me, iceberglakehouse.com, localskills.sh), ACP overviews
(dev.to, linkly.ai), Zed editor review (better-design.com).
