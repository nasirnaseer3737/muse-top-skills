# JetBrains workflow — Junie in Air, Junie CLI, AI Assistant

Verified 2026-12-13 against junie.jetbrains.com docs (Agent skills,
Guidelines and memory, Junie in JetBrains Air, Junie CLI quickstart,
Action Allowlist), jetbrains.com Air and AI Assistant docs, and the
JetBrains blog (Air in IDEs, Nov 2026). JetBrains AI naming moves
fast — re-verify after IDE upgrades.

## The three AI surfaces (do not confuse them)

| Surface | What it is | Where it runs |
| --- | --- | --- |
| **Junie** | JetBrains' own coding agent: plans and executes multi-step tasks, edits files, runs commands and tests, verifies | JetBrains Air inside the IDE, standalone Air app, Junie CLI in any terminal, GitHub Actions / GitLab CI |
| **JetBrains Air** | The workspace for running and reviewing coding agents; connects to agents over the Agent Client Protocol (ACP) | Inside JetBrains IDEs from 2026.3, plus a dedicated desktop app (and ReSharper in Visual Studio) |
| **AI Assistant** | The older in-editor AI layer: context-aware AI Chat, inline completion, next edit suggestions, in-editor generation, code insights, routine automation (docs, tests, commit messages, PR summaries) | Plugin in CLion, DataGrip, DataSpell, GoLand, IntelliJ IDEA, PhpStorm, PyCharm, Rider, RubyMine, RustRover, WebStorm (also Android Studio / ReSharper, outside those docs) |

Air hosts Junie plus other agents — Codex, Claude Agent (chat),
Claude Code (terminal), Gemini, GitHub Copilot, DeepSeek, OpenCode,
Cursor, Pi, Grok, Kimi, Kilo and more through ACP. Air itself is not
an AI provider and ships with no agents installed; each agent brings
its own sign-in and billing. Air can be disabled in
Settings | Plugins.

### The Junie plugin retirement (late 2026)

The standalone Junie IDE plugin is retiring: already off in 2026.3,
and on 2026.2 it stopped working on **3 December 2026**. Junie moved
into Air; the user's account, AI plan and `.junie/` files come with
it. AI Assistant remains available and supported as a separate plugin
until early 2027. Practical consequence for design work: a teammate
on 2026.2 who "lost Junie" needs Air (2026.3+ or the Marketplace Air
plugin), not a reinstall of the old plugin — and their guidelines,
skills and MCP config carry over unchanged.

## Guidelines — persistent context on every task

Guidelines are plain Markdown added to every Junie task. Lookup
order when a task starts:

1. **Custom path** (IDE only): Settings | Tools | Junie | Project
   Settings — supported file types `AGENTS.md` and legacy
   `guidelines.md`.
2. **`.junie/AGENTS.md`** in the project root — the preferred
   standard location. In the IDE plugin, if it exists it is used
   **exclusively** and nothing else is combined with it.
3. **`AGENTS.md` in the project root** — combined with
   `.junie/playbook.md` and every `.junie/rules/*.md` file, if
   present.
4. **Legacy (deprecated, still read):** `.junie/guidelines.md`, or
   the `.junie/guidelines/` folder (contents of all `.md` files
   inside are collected).

Global guidelines: `~/.junie/AGENTS.md`
(`%USERPROFILE%\.junie\AGENTS.md` on Windows). Project guidelines
always take precedence over global ones on conflict. Junie does not
natively read `CLAUDE.md` or `GEMINI.md`; on first opening a project,
Junie CLI checks for other agents' guidelines/memory files and
suggests importing them into `.junie/AGENTS.md`. No import syntax is
documented — guidelines are one flat file, so keep them short.

What belongs in guidelines for design work: the brief (one action,
audience, register), design tokens and where they live, never-dos,
and the project's install / lint / test / build / dev-server
commands. What does not: step-by-step procedures (that is a skill),
and anything only one task needs (that is the prompt).

## Agent skills — procedures that load when relevant

Skills follow the open Agent Skills format (`SKILL.md` + YAML
frontmatter, `name` and `description` required, optional `license`,
`compatibility`, `metadata`) and are portable across agents. At
startup Junie loads only skill metadata; when a task matches a
description, the full `SKILL.md` loads, and referenced materials or
bundled scripts are used as needed (progressive disclosure).

Locations (project scope wins on a name collision):

| Scope | Junie-specific | Cross-agent shared |
| --- | --- | --- |
| Project | `<projectRoot>/.junie/skills/<skill-name>/` | `<projectRoot>/.agents/skills/<skill-name>/` (trusted project) |
| User | `~/.junie/skills/<skill-name>/` (`%USERPROFILE%\.junie\skills\` on Windows) | `~/.agents/skills/<skill-name>/` |

- In Air, shared skills in `.agents/skills` are available to **all**
  agents; Junie additionally reads `.junie/skills`. In the task
  input, `/` opens the slash menu and skills appear after commands.
- Junie CLI: `/skills` lists discovered skills and turns individual
  ones on or off (`/skills <name> enable|disable`); enabled skills
  are also invocable as `/<skill-name>`. Default locations can be
  disabled with `--skill-default-locations false`.
- A folder without `SKILL.md` is not recognised as a skill.
  `scripts/`, `templates/` and `checklists/` subfolders are the
  documented optional extras.
- Portability: if a project already has `.cursor/skills/`,
  `.claude/skills/` or `.codex/skills/`, Junie CLI detects them and
  suggests importing into `.junie/skills/`. One shared
  `.agents/skills/` copy beats three drifting imports.
- JetBrains publishes example skills at
  `github.com/JetBrains/skills`; Junie can also generate a skill
  folder for you from a description — review what it writes before
  committing it.

## Modes — how much Junie may do

IDE / Air modes (mode picker in the prompt window; **Auto** lets
Junie choose):

- **Ask** — read-only: explore files, analyse code, understand
  structure, brainstorm, agree the plan. Cannot modify anything.
- **Code** — breaks the task into a multi-step plan and executes it
  while reporting progress: runs terminal commands, creates and
  edits files, runs tests, verifies. Afterwards you keep the
  changes and start a new task, or decline and roll everything back.
- **Think More** — deeper reasoning on the task when the decision
  (register, hierarchy) matters more than speed.

Junie CLI adds:

- **Plan mode** — read-only analysis that produces a design document
  before any code is written. Toggle with `Shift+Tab` or `/plan`;
  start directly with `junie --plan`. `/plan <prompt>` enables it and
  submits immediately.
- **Debug mode** — manages breakpoints, inspects runtime state and
  evaluates expressions against a live debugger session in a
  connected JetBrains IDE.
- **Subagents** — delegated sub-tasks with their own transcripts
  (`Ctrl+O` opens the selected subagent transcript).
- **Custom slash commands and custom subagents** live in the CLI
  surface (`.junie/commands/`, `.junie/agents/`); the IDE/Air surface
  is narrower (guidelines + skills + MCP). Hooks are Early Access —
  re-verify after upgrades.

## Approvals — Action Allowlist beats Brave mode

By default Junie asks for approval before sensitive actions: most
terminal commands, edits outside the project, MCP tool calls.

**Action Allowlist** (`~/.junie/allowlist.json`, or Settings |
Tools | Junie | Action Allowlist in the IDE): rules added from the
chat ("Always allow" / allow this command / allow similar commands —
Junie generates a regex for the pattern) or edited by hand. Five
action types: `fileEditing` (protected files inside the project,
e.g. build scripts and config), `executables` (terminal commands,
tests, builds), `mcpTools`, `readOutsideProject` (reads never grant
writes), `readSecretFile`. Each rule has a `prefix` (literal,
whole-token match for commands) or a `pattern` (glob: `*` within a
path segment, `**` across separators) and an `action` of `allow` or
`ask`. Rules evaluate top to bottom, first match wins; a chained
command is allowed only when every command it runs is allowed, and a
multi-line command always asks. Keep the list short and specific:
allowlist `npm run dev`, the test command and the contrast script —
not `npm` wholesale, and never a bare `git` prefix (it allows
`git push` too).

**Brave mode** controls how much approval Junie relies on (`/brave`
or `Ctrl+B` in the CLI; a toggle in the IDE task window):

- **Off** (default) — asks for every sensitive action not on the
  allowlist.
- **Auto** — a safety check auto-approves terminal commands it
  judges safe; still asks for risky/unrecognised commands and other
  sensitive actions.
- **On** — executes all sensitive actions without approval.
  JetBrains does not recommend it; prefer the allowlist.

**Sandbox mode** (Junie CLI, macOS/Linux, Early Access): wraps every
agent terminal command in an OS-level sandbox (`srt`) and restricts
native edit tools; stays on even when Brave mode is on. Policy in
`~/.junie/sandbox.json` (global only).

## MCP — external tools for the agent

Junie connects to Model Context Protocol servers for executable
functionality (file systems, databases, productivity tools, a
component/design-system lookup). Same `mcp.json` format in Air, the
IDE and the CLI:

- Project scope: `.junie/mcp/mcp.json` — committable and shared with
  the team (trust-gated in the CLI), so **keep secrets out**: Junie
  does not support security tokens in MCP configs.
- User scope: `~/.junie/mcp/mcp.json` — what Settings | Tools |
  Junie | MCP Settings edits; stays private to your account.
- CLI: `/mcp` lists, adds, enables, disables or authorises servers.
- Air shares guidelines, skills, extensions and MCP servers with
  Junie CLI, so one configuration serves both surfaces.

Name the habit in guidelines ("Before writing UI, look up the
component") — a connected server the agent never calls is dead
weight.

## Models and cost

JetBrains AI is multi-model; plan and IDE decide what is on offer.
Access routes: a JetBrains AI subscription (AI Free / AI Pro / AI
Ultimate / AI Enterprise, metered in AI credits), your own API keys
(BYOK, custom model profiles and proxies configured in `~/.junie/`
or `config.json`, shared into Air sessions), authorising an
integrated agent with a provider account, or installing external ACP
agents. In the CLI, `/models` assigns a model and reasoning effort
per workflow mode.

Two cost levers worth knowing for design work:

- **Junie Lite** — a free baseline model tier included with any
  JetBrains account (no card), in Air and Junie CLI, available until
  31 December 2026; the underlying model can change and no quota
  number is published. Fine for routine section builds and checks.
- **Eco mode** — plans with your selected model and delegates code
  edits to a more cost-efficient model on the same provider route.
  Spend the frontier model on register and hierarchy; let Eco do
  the typing.

## IDE strengths to lean on for design work

- **Inspections** flag unused CSS, missing alt text, invalid nesting
  and accessibility issues before the browser does — clear them,
  do not suppress them.
- **Refactorings** (rename symbol project-wide, extract
  component/partial) turn copy-pasted sections into components
  safely.
- **Run configurations** save the dev server per project and share
  it with the team; the same command is what you allowlist for
  Junie.
- **VCS tool window** reviews the final diff; AI-generated commit
  messages and self-review are available — read before accepting.
- **Global Prompt in Air** attaches selections, files, symbols, test
  results, VCS changes, console output or screenshots to any
  session from anywhere in the IDE.
- Pick the IDE by stack, not by habit: WebStorm (front-end),
  PhpStorm (PHP/WordPress), IntelliJ IDEA (Java/full-stack),
  PyCharm, GoLand, RubyMine, Rider, CLion, RustRover, DataGrip,
  DataSpell — AI Assistant and Air span all of them, so the design
  procedure does not change when the stack does.

## File map

```text
<project>/
  AGENTS.md                  # shared brief (all agents) — OR .junie/AGENTS.md, not both
  .junie/
    AGENTS.md                # Junie's preferred guidelines (exclusive if present)
    playbook.md              # combined with root AGENTS.md when present
    rules/*.md               # combined with root AGENTS.md when present
    guidelines.md            # LEGACY guidelines (deprecated, still read)
    skills/<name>/SKILL.md   # Junie-specific skills
    commands/*.md            # Junie CLI custom slash commands
    agents/*.md              # Junie CLI custom subagents
    mcp/mcp.json             # project MCP servers (no secrets — committable)
  .agents/
    skills/<name>/SKILL.md   # shared skills — every agent in Air reads these

~/.junie/
  AGENTS.md                  # global guidelines (project wins on conflict)
  skills/<name>/SKILL.md     # user-scope skills
  mcp/mcp.json               # user-scope MCP servers
  allowlist.json             # Action Allowlist rules
  sandbox.json               # sandbox policy (CLI, global only)
  config.json                # BYOK / custom models / proxies, hooks (EAP)
~/.agents/skills/<name>/     # user-scope shared skills
```

## Sources

- Junie docs: Agent skills, Guidelines and memory, Junie in
  JetBrains Air, Junie CLI quickstart, Action Allowlist, Junie Lite
  (junie.jetbrains.com/docs)
- JetBrains Air docs: Skills, Configure agent authorization
  (jetbrains.com/help/air)
- AI Assistant docs: About AI Assistant, Feature availability,
  Junie agent (jetbrains.com/help/ai-assistant)
- JetBrains blog: "Air in JetBrains IDEs: Run and Review AI Coding
  Agents" (11 Nov 2026), "AI-Assisted Java Application Development
  with Agent Skills" (26 Mar 2026)
- junie.jetbrains.com — Junie plugin retirement notice (off in
  2026.3; stops on 2026.2 on 3 Dec 2026)
