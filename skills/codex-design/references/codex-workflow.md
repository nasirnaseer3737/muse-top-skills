# Codex Workflow

How to work in Codex so the site stays buildable and publishable:
real HTML/CSS/JS files in a project folder, OpenAI's terminal
agent, Agent Skills in `.agents/skills`, `AGENTS.md` project
memory, sandbox and approval modes, `codex exec` headless runs,
MCP servers in `~/.codex/config.toml`, and the ChatGPT desktop
app sharing the same skills. Grounded in OpenAI's "Build skills
for ChatGPT and Codex" documentation at learn.chatgpt.com
(summarised live 2026-12-10 via moryu.dev/codex-skills) and the
Codex CLI flags and sandbox documentation (openai/codex README,
docs.arantic.com, cubic.dev), all read live on 2026-12-10.

## What Codex is

Codex is OpenAI's open-source terminal coding agent: it reads
your repository, edits files and runs commands inside a sandbox.
The same skills also work in the **Codex IDE extension** and the
**ChatGPT desktop app** — ChatGPT and Codex share one plugin
directory, and a standalone skill works in all three. A skill
inside a plugin also works in Chat and Work across ChatGPT on
web, desktop and mobile.

Install it (macOS Apple Silicon and x86_64, Linux x86_64 and
arm64, Windows):

```bash
npm install -g @openai/codex
```

On Linux and WSL2, install bubblewrap as well — Codex uses it
to sandbox commands (`sudo apt install bubblewrap` on Ubuntu /
Debian, `sudo dnf install bubblewrap` on Fedora). On macOS,
sandboxing works out of the box with Seatbelt; on Windows,
Codex uses a native Windows sandbox in PowerShell.

Sign in with `codex` (ChatGPT sign-in, or an API key). On a
remote or headless machine, `codex login --device-auth` signs
in with a device code (beta) — turn on device code login in
your ChatGPT security settings first. Codex caches credentials
in `~/.codex/auth.json` or your OS credential store.

## Agent Skills — where they live and how they load

Skills build on the open Agent Skills standard (agentskills.io):
a self-contained directory of instructions and assets,
discovered at session start, loaded only when the task matches
— on-demand expertise, unlike `AGENTS.md`, which is persistent
workspace-wide background.

**Discovery locations, in the order Codex scans them:**

| Scope | Location | Use it for |
| --- | --- | --- |
| Repository | `$CWD/.agents/skills` | Skills for one service or module |
| Repository | `$CWD/../.agents/skills`, folders above it inside the repository | Skills for a shared area of a monorepo |
| Repository | `$REPO_ROOT/.agents/skills` | Skills for everyone working in the repository |
| User | `$HOME/.agents/skills` | Your own skills, in every repository |
| Admin | `/etc/codex/skills` | Machine-wide skills for automation, SDK scripts or every user on a machine |
| System | Bundled with Codex | `skill-creator` and `skill-installer`, on by default |

- **Workspace skills are shared through Git.** A skill
  committed to `.agents/skills/` at the repo root works for
  everyone who clones the repository — that is the whole point
  of putting a design skill in the repo. Personal skills live
  in the home directory and follow the user across workspaces.
- **The older `.codex/skills/` path also works** (project
  `.codex/skills/`, personal `~/.codex/skills/`), and third-party
  guides still show it — but `.agents/skills/` is the location
  OpenAI's own docs now list, and it is the one shared with
  Claude Code, Cursor, AntiGravity and Gemini CLI.
- **Codex follows symbolic links** in these folders, so you can
  keep a skill in one place and link it into several
  repositories. If two skills share the same name, Codex does
  not merge them: both can appear in the picker, so give each
  skill a distinct name.
- **Lifecycle — progressive disclosure:** at the start, Codex
  only sees each skill's name, description and file path. It
  reads the full `SKILL.md` only when it decides to use that
  skill. Keep the body tight and point at `references/` for the
  heavy detail.
- **`name` must match the folder, exactly.** Only lowercase
  letters, numbers and hyphens, maximum 64 characters. A skill
  whose name does not match its directory silently fails to
  load.
- **`description` is the trigger.** It must say what the skill
  does AND when to use it, maximum 1024 characters. Put the
  main use case and trigger words at the start, and say what
  the skill is not for — a vague description means a skill
  that never fires.
- **Invoke a skill two ways:** explicitly — run `/skills`, or
  type `$` and the skill name in your prompt (`$codex-design`);
  or implicitly — Codex picks it by itself when your task
  matches the description. In the ChatGPT desktop app, skills
  also appear in the Skills section of the sidebar.
- **The starting list has a budget:** by default it uses at
  most 2% of the model context window, or 8,000 characters
  when the window size is unknown. If you install many skills,
  Codex shortens descriptions first, and for very large sets
  it may leave some skills out of the list and show a
  warning. You can change the budget, up to 10,000 tokens:

  ```toml
  [skills]
  max_context_tokens = 10000
  ```

  The budget only covers the starting list. Once Codex
  chooses a skill, it still reads the whole `SKILL.md`.
- **Turn a skill off without deleting it** — add an entry to
  `~/.codex/config.toml` (each entry takes exactly one
  selector; an absolute path matches one `SKILL.md` file, a
  name matches every skill with that name; when several
  entries match the same skill, the last one wins):

  ```toml
  [[skills.config]]
  path = "/path/to/skill/SKILL.md"
  enabled = false
  ```

  To turn off all bundled system skills for one project, put
  this in its trusted `.codex/config.toml`:

  ```toml
  [skills.bundled]
  enabled = false
  ```

  Restart Codex after changing the configuration.
- **Codex notices new and changed skills automatically.** If
  an update does not show up, restart Codex.

## AGENTS.md — the memory hierarchy

`AGENTS.md` is the always-on memory. Codex reads it before
doing any work: a global file in `~/.codex/AGENTS.md`, then one
file per folder from the project root down to where you
started, joined together, up to 32 KiB by default. Everything
in `AGENTS.md` is in the prompt for every task, whether the
task needs it or not.

That split decides what goes where:

- **Put rules that apply to every task in `AGENTS.md`:** the
  test command, the lint step before a pull request, naming
  conventions, folders never to touch, the design tokens.
- **Put a procedure you only need sometimes in a skill:**
  releasing, writing a changelog, migrating a database,
  fixing a failing CI run — or designing a website.
- **If `AGENTS.md` keeps growing toward its size limit with
  step-by-step procedures,** move each procedure into its own
  skill and leave a one-line rule behind.

Generate the scaffold with `/init` in a new project, then edit
what it generated — put the one action, the audience, the
register and the design tokens there so every session starts
from the same rules.

## Talking to the agent — slash commands

The commands that matter for design work:

| Command | What it does |
| --- | --- |
| `/init` | Generates an `AGENTS.md` scaffold in the current directory |
| `/skills` | Lists and picks skills |
| `/review` | Reviews the current changes (or a branch / pull request) |
| `/model` | Switches model mid-session |
| `/diff` | Shows what changed |
| `/permissions` | Sets what Codex can do without asking first |
| `/mcp` | Lists the MCP servers the session started |
| `/compact` | Summarises a long conversation so the build can continue |

Type `$` to see the skills you can mention. Attach a
screenshot or a diagram to the first prompt with
`--image` (`-i`); `--search` turns on live web search for
that run. Pick a model with `-m <name>` (for example
`gpt-5.6-terra`).

## Sandbox and approvals — two separate dials

Codex separates two questions people tend to merge:

- **The sandbox** decides what a command *can* do: which
  paths it can write and whether it can reach the network.
  Values: `read-only`, `workspace-write`,
  `danger-full-access`. Enforced by the OS — Seatbelt on
  macOS, Landlock and seccomp on Linux, a native sandbox on
  Windows.
- **The approval policy** decides when the agent must *ask a
  human* before running something. Values: `untrusted`,
  `on-request`, `never` (`on-failure` is deprecated in favour
  of `on-request` or `never`).

Combinations that matter:

| Goal | Flags | Effect |
| --- | --- | --- |
| Everyday work in a Git repo (Auto) | None, or `--sandbox workspace-write --ask-for-approval on-request` | Reads, edits and runs commands in the workspace; asks before editing outside it or using the network |
| Explore without changes | `--sandbox read-only --ask-for-approval on-request` | Reads files and runs commands in a read-only sandbox |
| Read-only script or CI job | `--sandbox read-only --ask-for-approval never` | Same sandbox, and it never asks |
| No limits | `--dangerously-bypass-approvals-and-sandbox` (alias `--yolo`) | No boundary at all — only inside an externally hardened environment such as a disposable container |

The recommended low-friction local setup is `codex
--sandbox workspace-write --ask-for-approval on-request`,
which is also the **Auto** preset. `--full-auto` still works
on `codex exec` but is deprecated and prints a warning; use
`--sandbox workspace-write` instead.

Rules that keep a design build safe:

- **Network access is off by default.** At launch, Codex
  checks whether the folder is under version control. In a
  version-controlled folder it recommends Auto; elsewhere it
  recommends read-only. Even when a folder is writable,
  `.git`, `.codex` and `.agents` inside it stay read-only.
- **Grant one extra directory** with `--add-dir <path>`
  (repeatable) instead of reaching for `--yolo`.
- **A build that needs the network** (an npm install, a font
  download) needs `sandbox_workspace_write.network_access =
  true` in `config.toml`, or it fails instead of asking.
- **Never run `--yolo` on a live project.** `--yolo`
  removes the enforceable boundary that approvals and
  Auto-review depend on. Managed organisations can disallow
  it through `requirements.toml`.
- **Do not run an unattended job in your real home
  directory.** `workspace-write` limits writes to the
  workspace plus temp directories by default, but reads can
  still be broad. Use a throwaway checkout or container, and
  give the agent only the model API key — never cloud admin
  or git push credentials.

## Headless mode — script the build

`codex exec` runs one task without the interactive UI — the
way to put a design pass into a script or CI:

```bash
codex exec "Build the hero section from docs/brief.md"
codex exec --sandbox workspace-write "Rebuild the pricing section from docs/brief.md"
codex exec --sandbox read-only --ask-for-approval never "Audit the homepage against AGENTS.md and report the issues"
```

- `codex exec` loads the same `~/.codex/config.toml`, so
  scripts and CI get the same MCP servers and profiles.
- It starts read-only: `--sandbox workspace-write` lets it
  write files. Combine with `--ask-for-approval never` for a
  run that must never ask — inside a throwaway checkout or
  container only.
- `codex resume` reopens the last session; `codex fork`
  branches one. Use `--config key=value` (`-c`) to override
  any config key for a single invocation.
- Flag names and accepted values change between releases —
  confirm them with `codex --help` and `codex exec --help`
  before pinning anything in a script.

## MCP — giving the agent real-world tools

Model Context Protocol servers connect the agent to external
tools and data. Configure them in `~/.codex/config.toml`
under `[mcp_servers.<name>]` — the CLI and the IDE extension
both read that one file, and neither notices an edit
mid-session, so restart whichever one you have open:

```toml
[mcp_servers.shadcnio]
url = "https://www.shadcn.io/api/mcp"
startup_timeout_sec = 20
default_tools_approval_mode = "writes"
```

- A server gets 10 seconds to start by default; raise it
  with `startup_timeout_sec` on a slow network.
- A line in `AGENTS.md` makes the lookup the habit for the
  whole repo: "Before writing UI, look up the component or
  block with the shadcn MCP, and install it with the command
  the server returns."
- **A server in a repo's `.codex/config.toml` never loads**
  until the project is trusted — mark it as trusted, or move
  the entry to `~/.codex/config.toml`.
- `/mcp` lists the servers the session started. If a server
  is missing, check the header reads
  `[mcp_servers.<name>]` and the rest of the file is valid
  TOML.
- An MCP server is how the agent reaches a design tool, a
  CMS or a deployment target it could not otherwise touch —
  configure the server once, in the workspace, and every
  agent session can use it.

## Skills vs plugins

- **A skill is the authoring format for one workflow.**
  One folder, one `SKILL.md`, one job.
- **A plugin is an installable bundle** that can hold one or
  more skills plus MCP servers, which add tools and context
  from services such as GitHub, Google Drive or Slack, and
  lifecycle hooks. Use a skill when you need reusable
  instructions for a focused task. Use a plugin when you
  want to share it widely, bundle several skills, or ship a
  skill together with a connection to another service.
- Standalone skills work in the ChatGPT desktop app, the
  Codex CLI and the IDE extension. Skills inside plugins
  also work in Chat and Work across ChatGPT on the web,
  desktop and mobile. ChatGPT and Codex share one plugin
  directory.
- To share your own skills with other people, package them
  as a plugin and publish it to the plugin directory when it
  is ready for review. In ChatGPT workspaces, you can also
  share a skill with teammates when your workspace settings
  allow it.

## Create the next skill

Two ways, both built in:

```text
$skill-creator
```

The built-in creator asks what the skill does, when it
should trigger, and whether it should be instructions only
or include scripts. Instructions only is the default. Start
with a task you already repeat, describe the steps, the
format and anything the skill must always include or avoid,
and add a template or a good example if you have one. If a
workflow is easier to show than to describe, Record and
Replay can watch you do it once and draft a skill from the
recording.

Or by hand — make a folder and put a `SKILL.md` in it:

```markdown
---
name: skill-name
description: Explain exactly when this skill should and should not trigger.
---

Skill instructions for ChatGPT or Codex to follow.
```

- **Prefer instructions over scripts** unless you need
  deterministic behaviour or external tooling. A script
  earns its place when the same input must always give the
  same output, such as parsing a file format, calling an API
  with exact parameters, or checking a result against a
  schema. Put the code in `scripts/` and tell Codex in
  `SKILL.md` when to run it and what to do with its output.
- Longer background material belongs in `references/`, and
  templates or sample files in `assets/`. Keeping `SKILL.md`
  itself short means Codex reads less when it loads the
  skill.
- The curated GitHub CI repair, PDF and Linear skills in
  openai/skills on GitHub are good models of how much to put
  where. Add curated ones with `$skill-installer <name>`
  (for example `$skill-installer linear`) — the installer can
  also download skills from other repositories when you ask
  it to. **Read a skill before you install it, the same way
  you would read a script,** because its instructions steer
  what Codex does and its scripts run on your machine.
- **Write the description first,** because it decides when
  the skill runs. Put the main use case and trigger words at
  the start, and say what the skill is not for.
- **Test the trigger:** try prompts that should start the
  skill and prompts that should not, and adjust the
  description until both behave. Try each new skill on a
  realistic request, and refine it when the result misses a
  step or drifts from the format you want.

## Optional skill settings — agents/openai.yaml

An `agents/openai.yaml` file inside the skill folder controls
how the skill looks in the ChatGPT desktop app, when it may
run, and which tools it depends on:

```yaml
interface:
  display_name: "Optional user-facing name"
  short_description: "Optional user-facing description"
  brand_color: "#3B82F6"
  default_prompt: "Optional surrounding prompt to use the skill with"
policy:
  allow_implicit_invocation: false
dependencies:
  tools:
    - type: "mcp"
      value: "openaiDeveloperDocs"
      description: "OpenAI Docs MCP server"
      transport: "streamable_http"
      url: "https://developers.openai.com/mcp"
```

The most useful setting is `allow_implicit_invocation`. It is
true by default. Set it to false for a skill that should only
run when you ask for it by name, such as a deployment or
anything with side effects: Codex then never picks it on its
own, but `$skill-name` still works. Declaring an MCP server
under `dependencies` tells Codex which tool the skill expects,
so the setup is smoother for whoever installs it. Other agents
ignore this file.

## Preview — serve it, verify in the browser

- **Serve from the terminal:** `python3 -m http.server
  8000` or the project's own dev server, then open it in a
  real browser. The terminal has no preview pane — that is a
  feature: the check is always the real page.
- **The real check is still a real browser:** open the page
  at 390px, 768px and 1440px in Chrome or Firefox, on a real
  phone and a real desktop. No horizontal scroll at any
  width, tap targets at least 44×44px, hero headline fitting
  without clipping.
- **Git, from the same window:** branch before a risky
  change, review diffs, commit one section at a time. A
  design change is a commit, and the site keeps its history.
  `/diff` shows exactly what the agent changed before you
  accept it.

## Breakpoints — pick one direction and keep it

In code, the breakpoint direction is yours to choose — which
is exactly why it must be chosen once, deliberately, and
never mixed.

- **Mobile-first:** the base styles are the phone;
  `min-width` queries add up — 640px, 768px, 1024px, 1280px.
  The small screen is the default, the large screen is the
  enhancement.
- **Desktop-first:** the base styles are the desktop;
  `max-width` queries go down — 1024px, 768px, 640px. The
  large screen is the default, the small screen is the
  override.
- **Never mix the two in one stylesheet.** A `min-width`
  query and a `max-width` query fighting over the same
  property is the hardest layout bug to find.
- **Never copy another tool's numbers blindly:** Framer's
  breakpoints are minimum-width, Webflow's cascade is
  desktop-first with fixed 991/767/478 thresholds. In code,
  use the project's own scale and write it down in the design
  tokens.

## From Figma, Framer, Webflow, VS Code or Gemini CLI

- **From Figma:** rebuild the design as HTML and CSS — a
  Figma frame becomes a `<section>`, auto layout becomes
  flexbox or grid, Figma variables become CSS custom
  properties. Check fonts, images, spacing and responsive
  behaviour after the rebuild; a copied layout is not a
  finished site.
- **From Framer:** rebuild components as code components,
  and Framer's minimum-width breakpoints as the project's own
  breakpoint direction — chosen once, written down, kept
  consistent.
- **From Webflow:** rebuild classes as CSS classes,
  components as code components, and Webflow's desktop-first
  cascade as the project's own direction. Exported Webflow
  code is a starting point, not a finished codebase — clean
  it, name it, own it.
- **From VS Code:** the same files, the same design system —
  the difference is only the harness. `AGENTS.md` plays the
  role `.github/copilot-instructions.md` plays in VS Code,
  and `.agents/skills/` plays the role of `.github/skills/`.
- **From Gemini CLI:** the same files, the same design
  system — `AGENTS.md` plays the role `GEMINI.md` plays in
  Gemini CLI, and `.agents/skills/` plays the role of
  `.gemini/skills/`.

## Troubleshooting

- **The skill does not appear at all:** check that the
  folder holds a file named exactly `SKILL.md` with name and
  description in its front matter, and that it sits in one of
  the scanned locations. Restart Codex if it still does not
  show.
- **Codex never picks it by itself:** the description
  probably does not match how you phrase the request.
  Rewrite it with the words you actually use, near the start.
  Also check that `allow_implicit_invocation` is not set to
  false.
- **Codex uses the wrong skill:** two descriptions overlap.
  Make each one narrower, and say in each what it is not
  for. If two skills share a name, rename one.
- **Some skills are missing from a long list:** with many
  skills installed, the starting list can run past its
  budget. Raise `skills.max_context_tokens`, or turn off
  skills you do not use.

## Sources

- OpenAI, "Build skills for ChatGPT and Codex"
  (learn.chatgpt.com), summarised live 2026-12-10 via
  moryu.dev/codex-skills — skill folder structure
  (`SKILL.md`, `scripts/`, `references/`, `assets/`,
  `agents/openai.yaml`), discovery locations (`.agents/
  skills` repo / user / admin / system), invocation (`/skills`,
  `$name`, implicit pick), progressive disclosure (2% of
  context window, 8,000 characters when unknown),
  `max_context_tokens` up to 10,000, `AGENTS.md` chain (global
  `~/.codex/AGENTS.md` + per-folder files, 32 KiB cap),
  `[[skills.config]]` enable/disable, `[skills.bundled]`,
  `$skill-creator` / `$skill-installer`, skills vs plugins,
  `allow_implicit_invocation`, instructions-over-scripts
  guidance, trigger testing, troubleshooting.
- OpenAI, "Skills and plugins" (learn.chatgpt.com),
  summarised 2026-12-10 — standalone skills work in the
  ChatGPT desktop app, Codex CLI and IDE extension; skills in
  plugins also work in Chat and Work across ChatGPT on web,
  desktop and mobile; ChatGPT and Codex share one plugin
  directory.
- OpenAI, "Custom instructions with AGENTS.md"
  (learn.chatgpt.com), summarised 2026-12-10 — `AGENTS.md`
  loads before any work, always-on rules vs on-demand skills.
- Codex CLI flags and configuration (docs.arantic.com/codex/
  flags), read live 2026-12-10 — global flags (`--cd`,
  `--add-dir`, `--model`, `--oss`), approval flags
  (`--ask-for-approval on-request|never`), sandbox flags
  (`--sandbox read-only|workspace-write|danger-full-access`),
  `--yolo` / `--dangerously-bypass-approvals-and-sandbox`,
  `--full-auto` deprecated on `codex exec`, `-c key=value`
  overrides, config layering from `~/.codex/config.toml`.
- Codex CLI approval modes and sandbox settings
  (dev.to, kuryzhev.cloud), read live 2026-12-10 — sandbox vs
  approval as separate dials, OS enforcement (Seatbelt,
  Landlock/seccomp), unattended-run profiles, `--add-dir`
  before `--yolo`, `requirements.toml` organisational
  control.
- How to use Codex CLI: install, config, models and CI
  (cubic.dev), read live 2026-12-10 — install (`npm install
  -g @openai/codex`, bubblewrap on Linux/WSL2), `codex login
  --device-auth`, `~/.codex/auth.json`, slash commands
  (`/init`, `/review`, `/model`, `/permissions`), `--image`
  (`-i`), `--search`, Auto preset, `.git` / `.codex` /
  `.agents` staying read-only.
- OpenAI Codex + shadcn/ui MCP (shadcn.io), read live
  2026-12-10 — `[mcp_servers.<name>]` in
  `~/.codex/config.toml`, CLI and IDE extension sharing one
  config file, `startup_timeout_sec`, `default_tools_
  approval_mode = "writes"`, repo `.codex/config.toml` only
  loading once the project is trusted, `codex exec
  --sandbox workspace-write` for headless runs.
- Agent Skills for Codex (alirezarezvani/claude-skills,
  raw.githubusercontent.com), read live 2026-12-10 —
  `.codex/skills/` install paths, `AGENTS.md` fallback,
  `--full-auto` compatibility, project vs global install.
