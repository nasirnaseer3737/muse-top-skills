# Gemini CLI Workflow

How to work in Gemini CLI so the site stays buildable and
publishable: real HTML/CSS/JS files in a project folder, Google's
open-source terminal agent, Agent Skills in `.gemini/skills`,
`GEMINI.md` project memory, custom `.toml` commands, subagents,
MCP servers, headless scripting, checkpointing and sandboxing.
Grounded in the google-gemini/gemini-cli README and the official
Agent Skills documentation at geminicli.com, both read live on
2026-12-09.

## The June 2026 transition — read this first

Gemini CLI changed who it is for in June 2026, and a skill that
pretends otherwise will send people down a dead end:

- **Enterprise Code Assist only:** Gemini CLI is designed for
  **Gemini Code Assist Standard / Enterprise** licenses and
  **Code Assist for GitHub** on Google Cloud. Access for those
  organisations remains unchanged.
- **Free tier and Google AI plans moved:** free individual access
  and **Google AI Pro / Ultra** (Google One) moved to
  **Antigravity CLI** (`agy`) on 18 June 2026. A free-account user
  who installs `gemini` today is on the wrong tool — point them
  at the `antigravity-design` skill instead.
- **Not tuned for Gemini 4+:** the CLI is not optimised for the
  Gemini 4 series (for example Gemini 4 Argon) or later
  generations, and Google says not to use it to benchmark models.
- **Still open source (Apache 2.0):** the repo stays public, with
  weekly preview (Tuesdays 23:59 UTC) and stable (Tuesdays 20:00
  UTC) releases, plus nightly builds.

Borrow the mechanism (a terminal agent that reads code, runs
commands and keeps memory in files), never the look.

## Install and sign in

Install one of these ways (Node 20+ for the npm route):

```bash
npx @google/gemini-cli        # run instantly, no install
npm install -g @google/gemini-cli
brew install gemini-cli       # macOS / Linux
sudo port install gemini-cli  # MacPorts
```

First run triggers sign-in. Three auth paths, in the order the
official README lists them:

1. **Google sign-in (OAuth)** — for a paid Code Assist licence,
   set the Cloud project first:
   `export GOOGLE_CLOUD_PROJECT="YOUR_PROJECT_ID"`, then `gemini`.
2. **Gemini API key** — `export GEMINI_API_KEY=<key>` from
   aistudio.google.com/apikey; best when a specific model or
   usage-based billing is needed.
3. **Vertex AI** — `export GOOGLE_API_KEY=<key>` plus
   `export GOOGLE_GENAI_USE_VERTEXAI=true`; the enterprise path.

Start in the project directory with `gemini`. Add more folders
with `gemini --include-directories ../lib,../docs`. Pick a model
with `gemini -m gemini-2.5-flash` (or `-m gemini-2.5-pro` for the
careful pass). Check the install with `gemini --version`.

## Agent Skills — where they live and how they load

The official Agent Skills documentation (geminicli.com/docs/cli/skills,
read 2026-12-09) is the authority. Skills are based on the open
Agent Skills standard (agentskills.io): a self-contained directory
of instructions and assets, discovered at session start, loaded
only when the task matches — on-demand expertise, unlike
`GEMINI.md`, which is persistent workspace-wide background.

**Discovery tiers, lowest to highest precedence:**

| Tier | Location |
| --- | --- |
| Built-in skills | shipped with Gemini CLI |
| Extension skills | bundled inside installed extensions |
| User skills | `~/.gemini/skills/` or the `~/.agents/skills/` alias |
| Workspace skills | `.gemini/skills/` or the `.agents/skills/` alias |

- **Workspace skills are shared through Git.** A skill committed
  to `.gemini/skills/` works for everyone who opens the
  repository — that is the whole point of putting a design skill
  in the repo. Personal skills live in the home directory and
  follow the user across workspaces.
- **Same name, higher tier wins.** Within the same tier, the
  `.agents/skills/` alias takes precedence over `.gemini/skills/`.
  The alias exists so one skill folder works across AI tools.
- **Lifecycle — discovery, activation, consent, injection:**
  Gemini CLI scans the tiers at session start and injects each
  skill's name and description into the system prompt. When a task
  matches a description, it calls the `activate_skill` tool. You
  see a confirmation prompt naming the skill, its purpose and the
  directory it will access. On approval, the `SKILL.md` body and
  folder structure join the conversation, and the skill directory
  is added to the agent's allowed file paths. The model then
  prioritises the skill's procedural guidance.
- **Progressive disclosure:** only name and description load at
  first; the body, references and scripts load only when the skill
  activates. Keep the body tight and point at `references/` for
  the heavy detail.
- **`name` must match the folder, exactly.** Only lowercase
  letters, numbers and hyphens, maximum 64 characters. A skill
  whose name does not match its directory silently fails to load.
- **`description` is the trigger.** It must say what the skill
  does AND when to use it, maximum 1024 characters. A vague
  description means a skill that never fires.
- **Manage skills in a session:** `/skills list [all] [nodesc]`
  shows discovered skills; `/skills link <path> [--scope
  user|workspace]` links a local skill; `/skills disable <name>`
  and `/skills enable <name>` toggle one; `/skills reload`
  refreshes the list.
- **Manage skills from the terminal:** `gemini skills list
  --all`; `gemini skills install
  https://github.com/user/repo.git --consent` (use `--path` for
  a sub-directory inside the repo, `--scope user|workspace` to
  choose where it lands); `gemini skills uninstall my-skill
  --scope workspace`. `--consent` skips the security confirmation
  — only use it for a source you trust.
- **The standard is portable:** skills written for Gemini CLI
  work in Claude Code, Cursor, AntiGravity and Codex, which read
  the same `SKILL.md` format from their own skill directories.

## GEMINI.md — the memory hierarchy

`GEMINI.md` is the most useful thing to set up, and the docs
describe it as a hierarchy, not a single file. The CLI loads
several and joins them before each prompt:

| Level | Location | Use it for |
| --- | --- | --- |
| Global | `~/.gemini/GEMINI.md` | your own rules, everywhere |
| Project | `GEMINI.md` at the repo root | the project's rules |
| Directory | `.gemini/GEMINI.md`, subdirectory `GEMINI.md` | scoped rules |

- **`/init`** analyses the directory and generates a tailored
  `GEMINI.md` scaffold — run it first in a new project, then edit
  what it generated. Put the one action, the audience, the
  register and the design tokens here so every session starts
  from the same rules.
- **`/memory show`** displays the concatenated memory from all
  active `GEMINI.md` files; **`/memory list`** lists their paths;
  **`/memory refresh`** reloads them without restarting.
- **Imports:** a `GEMINI.md` can import other files with `@path`,
  so the design tokens can live in one file and be pulled in.
- **Keep secrets out:** write build and test commands into
  `GEMINI.md`, and use `.geminiignore` to keep secrets and large
  directories (`.env`, `node_modules/`) out of context.

## Talking to the agent — @, !, and slash commands

- **`@path` injects a file or directory** into the prompt:
  `@docs/brief.md`, `@src/components/`. Use it for the brief, the
  references and the files under review.
- **`!command` runs a shell command** and returns the output:
  `!git status`, `!python3 scripts/check-contrast.py "#111"
  "#fafafa"`, `!python3 -m http.server 8000`. Use it for the
  build, the dev server and the checks.
- **Slash commands** control the session. The ones that matter
  for design work: `/help` (full list), `/init` (generate
  `GEMINI.md`), `/model` (switch model mid-session), `/chat`
  (save / resume / list named conversations), `/compress`
  (summarise a long conversation so the build can continue),
  `/memory` (show / refresh / list), `/skills` (list / link /
  disable / enable / reload), `/tools` (list available tools),
  `/mcp` (list configured MCP servers), `/restore` (roll back to
  a checkpoint), `/quit`.
- **Custom commands** are reusable prompts you define yourself:
  a `.toml` file in `~/.gemini/commands/` (personal) or
  `.gemini/commands/` (project) becomes a slash command.
  `design-review.toml` → `/design-review`; a subfolder
  namespaces it (`git/commit.toml` → `/git:commit`). A `.toml`
  command supports `{{args}}` for arguments, `!{shell}` to
  inject command output, and `@path` to inject files. Turn the
  repeated jobs — a section build, a contrast audit, a design
  review — into commands instead of retyping them.
- **Subagents** split the work: `.gemini/agents/<name>.md`
  defines a specialised agent with isolated context, scoped
  tools and its own system prompt; invoke with `@agent` or let
  Gemini CLI delegate on its own. Built-ins include a codebase
  investigator, a CLI helper, a generalist and a browser agent.
  One agent per job (layout, copy, checks) keeps a long build
  coherent.

## Headless mode — script the build

`gemini -p "prompt"` runs one task without the interactive UI —
the way to put a design pass into a script or CI:

```bash
gemini -p "Build the hero section from docs/brief.md"
gemini -p "Explain the architecture of this codebase" --output-format json
gemini -p "Run tests and deploy" --output-format stream-json
```

- `--output-format json` returns structured output for scripts;
  `stream-json` streams newline-delimited JSON events for long
  runs. Plain text is the default.
- Combine with `--approval-mode` for scripted runs, and keep the
  default (interactive approval) for anything that touches a
  live project.

## Approvals, sandboxing and trusted folders

- **Approval modes** control what the agent may do without
  asking: the default asks before edits and shell commands; plan
  mode drafts a plan first; yolo / auto-approve runs without
  asking. Keep the default for design work — approvals exist so
  a bad edit cannot ship itself. Never run yolo on a live
  project.
- **Sandboxing** (`GEMINI_SANDBOX=1`) isolates file and shell
  tools in a container (or macOS Seatbelt) for safer execution.
  Use it when the agent runs commands you did not write.
- **Trusted folders** control the execution policy per folder —
  trust the project folder, nothing else.
- **Checkpointing** saves pre-edit file snapshots with
  session-local rollback: enable it before a risky change and
  use `/restore` to roll back. A redesign gets a checkpoint
  first; the live site never carries an unreviewed experiment.
- **Token caching** and **`/compress`** keep long builds alive:
  when a session gets long, compress it instead of starting
  over — the decisions survive, the token bill does not.

## MCP — giving the agent real-world tools

Model Context Protocol servers connect the agent to external
tools and data. Configure them in `.gemini/settings.json`
(`mcpServers`) — or `~/.gemini/settings.json` for the user
level — and call them by name in the prompt:

```text
@github List my open pull requests
@slack Send a summary of today's commits to #dev channel
@database Run a query to find inactive users
```

An MCP server is how the agent reaches a design tool, a CMS or a
deployment target it could not otherwise touch — configure the
server once, in the workspace, and every agent session can use
it. Settings are hierarchical: flags beat environment variables,
which beat local, project and user settings, which beat the
defaults.

## Extensions

Extensions bundle commands, MCP servers and scoped `GEMINI.md`
into one distributable pack: `gemini extensions install
<name>`, `gemini extensions list`, `gemini extensions uninstall
<name>`. A team extension is how a shared design workflow —
commands plus memory plus tools — travels as one install.

## Preview — serve it, verify in the browser

- **Serve from the terminal:** `!python3 -m http.server 8000`
  or the project's own dev server, then open it in a real
  browser. The terminal has no preview pane — that is a feature:
  the check is always the real page.
- **The real check is still a real browser:** open the page at
  390px, 768px and 1440px in Chrome or Firefox, on a real phone
  and a real desktop. No horizontal scroll at any width, tap
  targets at least 44×44px, hero headline fitting without
  clipping.
- **Git, from the same window:** branch before a risky change,
  review diffs, commit one section at a time. A design change is
  a commit, and the site keeps its history. `!git diff` shows
  exactly what the agent changed before you accept it.

## Breakpoints — pick one direction and keep it

In code, the breakpoint direction is yours to choose — which is
exactly why it must be chosen once, deliberately, and never mixed.

- **Mobile-first:** the base styles are the phone; `min-width`
  queries add up — 640px, 768px, 1024px, 1280px. The small screen
  is the default, the large screen is the enhancement.
- **Desktop-first:** the base styles are the desktop; `max-width`
  queries go down — 1024px, 768px, 640px. The large screen is the
  default, the small screen is the override.
- **Never mix the two in one stylesheet.** A `min-width` query and
  a `max-width` query fighting over the same property is the
  hardest layout bug to find.
- **Never copy another tool's numbers blindly:** Framer's
  breakpoints are minimum-width, Webflow's cascade is
  desktop-first with fixed 991/767/478 thresholds. In code, use
  the project's own scale and write it down in the design tokens.

## From Figma, Framer, Webflow or VS Code

- **From Figma:** rebuild the design as HTML and CSS — a Figma
  frame becomes a `<section>`, auto layout becomes flexbox or
  grid, Figma variables become CSS custom properties. Check fonts,
  images, spacing and responsive behaviour after the rebuild; a
  copied layout is not a finished site.
- **From Framer:** rebuild components as code components, and
  Framer's minimum-width breakpoints as the project's own
  breakpoint direction — chosen once, written down, kept
  consistent.
- **From Webflow:** rebuild classes as CSS classes, components as
  code components, and Webflow's desktop-first cascade as the
  project's own direction. Exported Webflow code is a starting
  point, not a finished codebase — clean it, name it, own it.
- **From VS Code:** the same files, the same design system — the
  difference is only the harness. `GEMINI.md` plays the role
  `.github/copilot-instructions.md` plays in VS Code, and
  `.gemini/skills/` plays the role of `.github/skills/`.

## Sources

- google-gemini/gemini-cli README (raw.githubusercontent.com),
  read live 2026-12-09 — June 2026 transition (Enterprise Code
  Assist only; free / Google AI Pro / Ultra moved to Antigravity
  CLI 18 June 2026; not tuned for Gemini 4+), install
  (`npx @google/gemini-cli`, `npm install -g`, Homebrew,
  MacPorts, Anaconda), auth (OAuth with
  `GOOGLE_CLOUD_PROJECT`, `GEMINI_API_KEY`,
  `GOOGLE_GENAI_USE_VERTEXAI`), headless mode (`-p`,
  `--output-format json|stream-json`), `--include-directories`,
  `-m` model choice, MCP in `~/.gemini/settings.json`,
  checkpointing, token caching, trusted folders, sandboxing,
  weekly preview/stable release rhythm.
- Gemini CLI Agent Skills documentation
  (geminicli.com/docs/cli/skills), read live 2026-12-09 —
  discovery tiers (built-in, extension, user
  `~/.gemini/skills/` or `~/.agents/skills/`, workspace
  `.gemini/skills/` or `.agents/skills/`), precedence
  (`.agents/skills/` wins within a tier), lifecycle (discovery →
  activation via `activate_skill` → user consent → injection →
  execution), progressive disclosure, `/skills list|link|disable|
  enable|reload`, `gemini skills list|install|uninstall`,
  `--scope user|workspace`, `--path`, `--consent`, open Agent
  Skills standard at agentskills.io.
- Gemini CLI slash-command and cheatsheet references (explainx.ai,
  laohand.com), read 2026-12-09 — 50+ built-in commands
  (`/init`, `/memory show|refresh|list`, `/compress`, `/chat`,
  `/restore`, `/model`, `/tools`, `/mcp`), custom `.toml`
  commands (July 2025, `{{args}}`, `!{shell}`, `@path`,
  namespaces), subagents in `.gemini/agents/<name>.md`,
  `GEMINI.md` hierarchy, `.geminiignore`, approval modes,
  `GEMINI_SANDBOX=1`, `gemini extensions install`, `gemini mcp
  add|list|enable|disable`, `gemini skills` subcommand.
