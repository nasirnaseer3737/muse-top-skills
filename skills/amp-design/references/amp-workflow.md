# Amp Workflow Reference

Verified 2026-12-20 against the official Amp documentation (Skills,
AGENTS.md and Configuration pages at ampcode.com, crawled 2026-12-20) and
2026 guides reading the current product. Amp changes fast — modes, the
Dial and custom commands all came and went — so treat any undated guide
as suspect and re-check the docs before quoting a setting.

## What Amp is

- A hosted coding agent from ampcode.com. It began inside Sourcegraph and
  has been made by an independent company since it spun out in
  December 2025.
- Surfaces: the `amp` CLI (macOS, Linux, Windows through WSL), native
  desktop apps (including Windows since November 2026), iOS and Android
  apps, and the web app. Editor extensions for VS Code and Cursor were
  announced for retirement in favour of the CLI and orbs; older guides
  still centre on them.
- Install the CLI with `curl -fsSL https://ampcode.com/install.sh | bash`,
  then log in with an Amp account. For scripts and CI, use an access
  token from Settings as `AMP_API_KEY` (tokens start with `sgamp_`); the
  `amp login` session token expires within an hour and the CLI rejects
  it in execute mode.
- Amp is not tied to one model vendor. It can run on Amp credits, your
  ChatGPT subscription, your Claude subscription (in its Claude Code
  mode), or your own API keys. `amp.showCosts` (default true) shows what
  each thread costs.

## Threads, orbs and runners

- Every conversation is a **thread** with a URL like
  `https://ampcode.com/threads/T-…`. Threads sync to your account and
  record prompts, file modifications with diff statistics, tool usage,
  execution metadata and model costs.
- Visibility ranges from private to public-searchable. Threads started
  outside a workspace are private. `amp threads share T-… --visibility
  unlisted` makes one shareable; check visibility before sending a link
  outside the team.
- `amp threads continue T-…` resumes a thread in the terminal;
  `amp threads markdown T-…` exports it. Typing `@T-…` in a prompt pulls
  another thread in as context — the design brief thread can feed the
  build thread.
- An **orb** is a cloud machine Amp creates for one thread.
  `amp -ox "<prompt>"` sends work to an orb, prints the thread URL and
  exits while the agent keeps working. Orb threads cannot read files on
  your computer, so importing local skills or assets needs a CLI thread
  on that machine.
- A **runner** is a machine you host that serves threads
  (`amp --no-tui`). `amp.runner.autoUpdate.enabled` (default true) lets
  runners update between threads; `amp.runner.env.enabled` (default
  false, user/managed settings only) lets a runner inject the Secrets &
  Env Vars configured on ampcode.com into shell commands, MCP servers
  and plugins.
- Existing threads pick up changed guidance, skills and settings on
  Reload Configuration (`thread: reload configuration` in the CLI, the
  `reload_configuration` tool, or the web app command), automatically
  after an hour idle, when unarchived, or when resumed from a paused
  orb. Running `amp skills list` in another shell does not reload an
  existing session.

## Model selection — selector now, modes before

- Current: a **model selector**. New threads start on **Staff Pick**
  (the model the Amp team recommends) unless Settings → Model Selector
  → New Threads Start On says Last Choice or a fixed model. Ctrl+S
  picks a model, arrow keys set effort, and switching mid-thread is
  allowed — but the first message after a switch costs more because the
  prompt cache belongs to one model.
- Replaced: the four-mode **Dial** (low / medium / high / ultra, also
  Ctrl+S) and, before it, the **smart / rush / deep** modes (smart on a
  frontier reasoning model, rush on faster cheaper models, deep on
  extended thinking). Guides describing modes as the way to choose are
  describing an older Amp; the underlying idea — match model and effort
  to task difficulty — survives in the selector.
- Subagents run alongside the main thread (for example an oracle for
  architecture and review, a code-search librarian). Treat their output
  as advice to verify in the diff, not as approval.

## AGENTS.md guidance

Amp looks in `AGENTS.md` files for codebase structure, build/test
commands and conventions:

| File | Loaded when |
| --- | --- |
| `AGENTS.md` in cwd and parent directories up to `$HOME` | always |
| Subtree `AGENTS.md` files | when the agent reads a file in that subtree |
| `~/.config/amp/AGENTS.md`, `~/.config/AGENTS.md` | always (personal) |
| `/etc/ampcode/AGENTS.md`, `/Library/Application Support/ampcode/AGENTS.md`, `%ProgramData%\ampcode\AGENTS.md` | always (system/organisation) |
| Workspace Global AGENTS.md (Workspace Settings → Instructions) | always, before personal and repository guidance; not for subagents or raw custom agents |
| Personal Global AGENTS.md (Settings → Instructions) | always, including Claude Code agent threads |
| `.claude/rules/` at the workspace root | always (Claude Code rules are included) |

- In a directory with no `AGENTS.md`, Amp loads `AGENT.md` or
  `CLAUDE.md` instead. The plural `AGENTS.md` is the convention; the
  singular file is a fallback, not a second source.
- Mention other files from an agent file to pull them in:
  `See @docs/*.md`, `When making commits, see
  @doc/git-commit-instructions.md`. Glob patterns are supported.
- Granular guidance: put `globs` in the YAML frontmatter of a mentioned
  file so it loads only when matching files are read. This keeps a long
  design-token or component doc out of threads that never touch styles.
- `AMP_IGNORE_GUIDANCE_FILES` takes a colon-delimited list of globs
  matched against absolute paths; `'*'` ignores all guidance files.
- Amp offers to generate an `AGENTS.md` when none exists, and can update
  one from a thread ("Update AGENTS.md based on what I told you in this
  thread"). Review what it writes before committing — guidance is code
  for every future thread.
- Design use: tokens and hard constraints in the root `AGENTS.md`,
  component rules in a subtree file, the long token catalogue in a
  glob-scoped mentioned file. The design *procedure* belongs in a skill,
  not in always-on guidance.

## Skills

- A skill is a directory with `SKILL.md` (YAML frontmatter `name` +
  `description`) and optional `scripts/`, `references/` and templates,
  accessed by paths relative to the skill directory. Amp lists every
  discovered skill's name and description for the model and loads the
  body only when the model invokes it. There are no user-invokable
  skills (removed 2026-05-06) and no custom slash commands (replaced by
  skills) — the description is the trigger.
- A built-in `building-skills` skill creates and installs skills on
  request. Project skills are saved under `.agents/skills/` and
  committed with the project. `amp skill add <source>` installs from a
  GitHub repository, a Git URL or a local path; `--global` installs
  under `~/.config/agents/skills/` on the current machine only.
- Precedence — first skill with a given frontmatter `name` wins:
  1. `~/.config/agents/skills/`
  2. `~/.agents/skills/`
  3. `~/.config/amp/skills/`
  4. `.agents/skills/` in the project and searched parent directories
  5. `.claude/skills/` in those directories
  6. `~/.claude/skills/`
  7. `~/.claude/plugins/cache/`
  8. Directories in `amp.skills.path`, in configured order
  9. Personal skills repository (hosted)
  10. Active workspace skills repository (hosted)
  11. Official Amp skills
- Local skills mask repository skills of the same name; a personal skill
  masks a workspace skill; both mask official skills. The three global
  folders beat the project folder — the most common "why is the old
  version loading" cause. `amp.skills.disableClaudeCodeSkills` skips the
  Claude-compatible locations; `amp.skills.disableGlobalAgentsSkills`
  skips `~/.config/agents/skills/` and `~/.agents/skills/`.
- Local directories are searched recursively up to five directories
  below each skills root. A directory plugin can register a bundled
  skill under the qualified name `<plugin-name>:<skill-name>`.
- Inspect with `amp skills list` (`--json` for machine-readable output)
  or the Ctrl+O command palette (`skills: list`). Reload with
  `thread: reload configuration`.
- Hosted repositories: personal skills follow you everywhere; workspace
  skills are managed by workspace admins for everyone. Each scope is
  its own Git repository (`amp skills repositories` lists them;
  `amp clone user-skills` / `amp clone workspace-skills` clone them;
  `amp skill import` / `amp skill update` manage shared imports). Ask
  Amp in a thread to create or update one — it prepares the change in a
  checkout, reviews and commits, and asks before pushing. Share a
  personal skill from Personal Settings → Skills → Share.
- Hosted limits: 200 skills per repository (a push beyond that keeps
  only the first 200 directories alphabetically, silently), 200 files
  per skill including `SKILL.md`, 10 MiB per file, 25 MiB per skill,
  25 MiB per repository, text files only. These limits do not apply to
  project or machine-local folders. In a hosted repository each skill
  is an immediate child directory of the root with `SKILL.md` directly
  inside, and the directory name must match frontmatter `name`.

## Settings

- User settings: `~/.config/amp/settings.json` or `.jsonc` (Windows:
  `%USERPROFILE%\.config\amp\settings.json`). Workspace settings: the
  nearest `.amp/settings.json` or `.jsonc`, searched upward from the
  working directory to the repository root. `amp config edit` opens the
  user file; `amp config edit --workspace` the workspace file.
- Workspace values override user values, except `amp.keymap`, where user
  entries win. All keys use the `amp.` prefix (one dotted key, not a
  nested object — `amp.mcpServers`, not `amp: { mcpServers: … }`).
  Add the published JSON schema (`ampcode.com/cli-settings.schema.json`)
  for editor validation and completion.
- Ignored in workspace settings, by design, because anyone who can change
  a repository could otherwise choose them for you: `amp.url`,
  `amp.proxy`, `amp.runner.env.enabled`, `amp.dangerouslyAllowAll`,
  `amp.mcpPermissions`, `amp.mcpTrustedServers`, `amp.workspaces`. Set
  them in user or managed settings
  (`/etc/ampcode/managed-settings.json` on Linux,
  `/Library/Application Support/ampcode/managed-settings.json` on macOS).
- Keys that matter for design work: `amp.tools.disable` (array, default
  `[]`; `builtin:toolname` disables only the built-in, `*` globs work;
  `amp tools list` lists built-ins), `amp.mcpServers`,
  `amp.skills.disableClaudeCodeSkills`,
  `amp.skills.disableGlobalAgentsSkills`, `amp.skills.path`,
  `amp.showCosts`, `amp.notifications.enabled`,
  `amp.thread.autoArchiveOnQuit`, and the commit-trailer toggles
  `amp.git.commit.ampThread.enabled` /
  `amp.git.commit.coauthor.enabled`.

## Tool bounds and safety

- Out of the box Amp runs tools and shell commands **without asking for
  approval**. There is no portable allow/ask/deny permission file to
  copy from another agent; bounds are Amp-native:
  - `amp.tools.disable` removes tools from the thread entirely.
  - `amp.mcpPermissions` (user/managed settings only) matches local
    servers by command and args and remote servers by URL; the first
    matching rule wins and a server with no matching rule is allowed —
    end with a blocking rule and allow-list each installed server.
  - Remote MCP tool permission per server: Allow, Ask First (thread
    owner approves each call), or Disabled.
  - A `tool.call` policy plugin in `.amp/plugins/` (project) or
    `~/.config/amp/plugins/` (all projects) runs before each built-in,
    MCP or plugin tool call and can allow, reject, rewrite the input or
    ask you to confirm. Project plugins apply when you run Amp in that
    project — review them like dependencies, because a plugin is code
    that can also edit settings.
  - Orbs are sandboxed cloud machines; run risky or unfamiliar
    repositories there or in a disposable container/VM, away from your
    main machine.
- Amp reports SOC 2 Type II and redacts common secret formats before
  they enter threads. Threads still sync to ampcode.com and orb threads
  run on Amp's machines — hosted is hosted. Never put `AMP_API_KEY` or
  other secrets in `AGENTS.md`, committed settings or prompts.

## MCP servers

- Add with `amp mcp add <name> -- <command>` or a URL, or declare under
  `amp.mcpServers` in user or workspace settings. Stdio entries carry
  `command`, `args`, `env`; remote entries carry `url`, `headers` and an
  optional transport. Workspace servers must be approved
  (`amp mcp approve`); orbs ask separately.
- Amp recommends bundling servers in skills over global configuration. A
  skill defines servers in a sibling `mcp.json` or in the `mcpServers`
  frontmatter field; if both exist, frontmatter wins and `mcp.json` is
  ignored. Amp connects when it discovers the skill but hides the tools
  until the skill loads; a same-named server from a CLI flag or direct
  configuration takes precedence and stays visible.
- `includeTools` (names or globs) limits what a server exposes — fewer
  tools, better model performance. Local servers start in the thread's
  working directory; `${AMP_SKILL_DIR}` in `command`, `args` or `env`
  expands to the skill directory for shipped scripts.
- Design use: bundle a browser server in the design skill with
  `includeTools` limited to navigation, screenshot, click and fill, so
  visual checks are one skill-load away and absent from every other
  thread.

## Execute mode and automation

- `amp -x "<prompt>"` runs one prompt and exits; redirecting stdout
  turns execute mode on by itself. `amp -ox "<prompt>"` runs it on an
  orb. `--model` and `--effort` select the model for a scripted run
  (`--effort` requires `--model` in execute mode).
- CI needs the `sgamp_` access token as `AMP_API_KEY`, not the login
  session. Scripted design audits (contrast, responsive screenshots,
  token drift) fit execute mode; open-ended design judgement does not —
  a script cannot read the hero out loud.

## Costs and privacy, plainly

- You pay for model usage through Amp credits or your own subscriptions
  and keys; thread costs are visible with `amp.showCosts`. Model
  switching mid-thread, global MCP servers in every context, and
  always-on guidance that should have been a skill are the three quiet
  cost leaks.
- Prompts, attached files and thread history sync to ampcode.com.
  Client work under terms that forbid hosted agents does not belong in a
  thread, orb or otherwise. Check thread visibility before sharing.

## Migration table — older Amp, current Amp

| Older guide says | Current Amp |
| --- | --- |
| Smart / rush / deep modes | Model selector with Staff Pick default; Ctrl+S, arrows for effort |
| Dial: low / medium / high / ultra | Replaced by the model selector |
| Custom slash commands in `.agents/commands/` | Skills in `.agents/skills/`; commands removed |
| User-invokable skills | Removed 2026-05-06; the model loads skills by description |
| `AGENT.md` as the guidance file | `AGENTS.md` plural; singular is a fallback only |
| VS Code / Cursor extension as the main surface | CLI, desktop/mobile apps, web app and orbs; extensions retiring |
| Skills only on this machine | Hosted personal and workspace skill repositories, plus local folders |
| Portable permission lists from other agents | Amp-native bounds: `amp.tools.disable`, `amp.mcpPermissions`, `tool.call` plugins |
