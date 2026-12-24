# Augment Code workflow — verified 2026-12-24

Sources: docs.augmentcode.com (Agent Skills, Rules & Guidelines,
Tool Permissions, Hooks, Settings, What's new in Auggie 1.x — pages
updated 2026-12-14) plus 2026 guides reading the official docs,
pricing page and the augmentcode/auggie repository (checked
2026-12-12 to 2026-12-24). Augment ships fast and ownership moved in
October 2026; treat every version, model and price below as a dated
snapshot and re-check the docs before relying on it.

## What Augment is

Four parts share one Context Engine:

1. **IDE extensions** — VS Code (`augment.vscode-augment`) and
   JetBrains plugins bring Agent and Chat into the editor; Vim and
   Neovim get chat and completions. Code completions and Next Edit
   were deprecated for several individual plans on 2026-03-31;
   Agent and Chat are the centre now.
2. **Auggie CLI** — the same agent and index in a terminal:
   interactive TUI, `auggie --print` for scripts and CI (structured
   output with `--mode json`), an ACP mode for editors such as Zed,
   and an MCP server mode (`auggie --mcp`) serving
   `codebase-retrieval` to other agents.
3. **Context Engine** — a live semantic index of the codebase,
   also sold standalone as an MCP server and SDK.
4. **Cosmos** — cloud (or self-hosted daemon) agents in sandboxed
   environments, woken by triggers: GitHub, Linear, Slack,
   PagerDuty, webhooks, cron. Experts, environments, triggers and
   integrations are the building blocks; quality gates pause work
   for human review.

Ownership: on 2026-10-08 Harness announced acquiring Cosmos, the
Auggie CLI and the Code Context Engine from Augment, with the team
moving over. Announcements said little about the IDE extensions'
future, so extension-specific behaviour is the part most likely to
change.

## Context Engine and indexing

- Opening a workspace with Augment enabled uploads the codebase to
  Augment's cloud and indexes it — usually under a minute, longer
  on a big repository. The index is per developer, follows the
  branch, and is claimed to update within seconds of a change.
- `.gitignore` and a root `.augmentignore` decide what is indexed.
  `.augmentignore` uses gitignore glob syntax in both directions:
  plain patterns exclude tracked files; a `!` prefix includes
  something `.gitignore` excludes (for example `!node_modules` if
  dependency code must be searchable).
- Extra repositories and folders can be added to the workspace
  context so retrieval crosses repo boundaries — the design-system
  repo beside the site repo is the design use case.
- Self-hosted Cosmos daemons run agents on your machines, but the
  index itself is still described as stored in Augment's cloud.
- Design consequence: retrieval quality is set by ignore hygiene
  and by what the repo already contains. Exclude secrets, build
  output and vendored code first; a missing component is an ignore
  question before it is a build question.

## IDE modes and checkpoints

Pick the mode from the dropdown in the Augment panel input box:

| Mode | Behaviour | Design use |
| --- | --- | --- |
| Agent | Edits files; pauses before terminal commands and external integration calls (play button to run, three dots then Skip) | Default for design builds — judgement with a human approving commands |
| Agent Auto | Edits, runs commands and calls MCP tools without asking | Mechanical restyles on a committed tree only |
| Chat | Explains code, suggests changes applied one at a time | Brief, register and component archaeology before editing |

Checkpoints snapshot the work so a bad section rolls back without
git surgery. Native integrations (GitHub, Jira, Linear and others)
are callable from the agent; each external call in Agent mode is an
approval point.

## Auggie CLI 1.x

- Install: `npm install -g @augmentcode/auggie`, Node.js 20 or
  later; macOS, Linux and Windows via WSL. Release channels moved
  during 2026 (`prerelease` for 1.x, `v0-release` for 0.x, then
  `latest` for the 1.x rewrite) — check `auggie --version` before
  trusting a guide's flags. Running `auggie` in a project indexes
  it automatically.
- 1.x is a rewrite (built on the pi coding agent, per the 1.2.0
  notes). Breaking changes from 0.x: `/config` became `/settings`
  (changes always save to `~/.augment/settings.json`); personas
  were removed in favour of custom agents, rules and
  `.augment/APPEND_SYSTEM.md`; tool names shortened (`read`,
  `edit`, `write`, `grep`, `find`, `bash` replacing `view`,
  `str-replace-editor`, `save-file`, `grep-search`,
  `file-search`, `launch-process`).
- Session tools: `/compact` summarises a long conversation,
  `/tree` jumps between session branches, `/worktree` manages git
  worktrees, `/export` saves a session, `/permissions` shows and
  edits active permission rules, `/hooks` flags stale hook
  matchers, `/reload` applies keybinding changes.
- Headless: `--print` runs one instruction and exits; non-
  interactive runs cannot answer `ask-user` permissions, which
  then deny. Give headless design passes a complete brief and a
  permission set that allows exactly the build and test commands.

## Skills — discovery, precedence, invocation

Skills follow the agentskills.io specification: a folder with
`SKILL.md`, YAML frontmatter `name` (1–64 chars, lowercase
alphanumerics and hyphens, no leading/trailing or consecutive
hyphens, must match the folder) and `description` (1–1024 chars,
what it does and when to use it).

Discovery order (first wins on a name clash):

| Location | Scope |
| --- | --- |
| `~/.augment/skills/` | User — highest precedence |
| `<workspace>/.augment/skills/` | Workspace, version-controllable |
| `~/.claude/skills/` | User, Claude Code compatible |
| `~/.agents/skills/` | User, industry-standard location |
| `.augment/skills/`, `.claude/skills/`, `.agents/skills/` in the current directory and parents | Workspace, searched up to the git root |

- `--skill <path>` loads a skill file or folder for one run
  (repeatable); paths can also sit in the `skills` array of
  `settings.json`; `--no-skills` disables discovery while explicit
  `--skill` folders still load.
- Interactive Auggie registers each skill as `/skill:<name>`; text
  after the command is passed with the instructions. `/skill:`
  lists what loaded. `enableSkillCommands: false` in settings
  turns the commands off; description matching still loads skills.
- VS Code: skills are a Public Beta opt-in from Settings in
  0.789.0 and later, with Auto (injected into every conversation),
  Manual (on demand via the `/` menu) and Disabled modes.
- Skills versus rules: skills are specialised domain knowledge,
  discovered by metadata, cross-platform; rules are general
  project conventions, always or content-triggered, Augment-
  specific. A design procedure is a skill; token law is a rule.

## Rules and guidelines

- **Workspace rules**: files in `<workspace>/.augment/rules/`
  (Markdown, `.mdc` also read). Three types — Always (every
  prompt), Auto (attached when the description matches), Manual
  (@-mention in the IDE). Auggie 1.x also attaches manual rules
  typed as `$rule-name` in a message; the CLI frontmatter values
  are `always_apply` and `agent_requested`, and older CLI docs
  say Manual rules are skipped in the CLI — verify against your
  version before depending on manual attachment headlessly.
- **User rules**: `~/.augment/rules/`, all workspaces, always
  treated as Always regardless of frontmatter.
- **Hierarchical rules**: `AGENTS.md` and `CLAUDE.md` in
  subdirectories load for work under them, walking up to the
  workspace root. Only those two filenames are hierarchical;
  `.augment/rules/` loads from the root only.
- **Workspace guidelines**: legacy root `.augment-guidelines`,
  committed so the team shares them; auto-imported as rules.
- **User guidelines**: Settings-managed, stored per IDE (VS Code:
  `~/.augment/user-guidelines.md`); they do not propagate between
  VS Code and JetBrains.
- **Budgets**: user guidelines max 24,576 characters; workspace
  guidelines plus rules share 49,512. Over the limit the IDE warns
  and applies manual rules first, then always and auto, then
  `.augment-guidelines`. Short specific rules get followed; long
  ones waste context and lose their tail.
- Rule-writing guidance from the docs: lists, simple clear
  language, pinned versions, named libraries and rejected
  anti-patterns, links to defining documents. Vague or obvious
  preferences and general good-practice statements do not help.

## Permissions and settings tiers

`toolPermissions` is enforced by the Auggie CLI and Cosmos cloud
agents — not by the IDE extension. Same configuration, same
behaviour in CLI and cloud.

- Five types: `allow`, `deny`, `ask-user` (denied with no
  interactive UI), `webhook-policy` (external HTTP decision),
  `script-policy` (local script decision).
- Inside one policy rules evaluate top-down, first match wins.
  Across policies (each settings file, plus the `--permission`
  flag) the most restrictive match wins:
  `deny` > `webhook-policy` > `script-policy` > `ask-user` >
  `allow`. A `--permission` deny therefore always takes effect.
- Settings files, highest to lowest precedence: managed
  `/etc/augment/settings.json` (Windows:
  `C:\ProgramData\augment\settings.json`, admin-set, immutable),
  `.augment/settings.local.json` (personal, uncommitted),
  `.augment/settings.json` (committed, team policy),
  `~/.augment/settings.json` (personal defaults; where `/settings`
  writes). Files are JSONC — comments and trailing commas allowed.
  Permission rules from all tiers combine; MCP and plugin entries
  replace rather than deep-merge.
- A malformed permission rule is dropped with a startup warning in
  current versions — read the warning instead of assuming the
  policy held. `/permissions` shows the active set from every
  source.

## Hooks

- Configured in the same `settings.json` tiers; every matching
  hook runs. Enabled plugins can add hooks from `hooks/hooks.json`;
  Cosmos also reads hooks from its VFS settings.
- Events: `PreToolUse` and `PostToolUse` run synchronously (the
  agent waits) and also fire for subagent tool calls; only
  `PreToolUse` can block. `Stop`, `SessionStart`, `SessionEnd`,
  `PromptSubmit` and `Notification` run in the background for the
  main agent only.
- Matchers are case-insensitive regex over tool names. 1.x short
  names are current; 0.x names still match for now and `/hooks`
  flags them. `bash` hook payloads no longer list changed files —
  use `git status` or `git diff` inside the hook.
- Design use: a `PreToolUse` hook running the contrast script or
  blocking edits to generated folders is deterministic in a way a
  rule is not.

## Subagents and custom agents

- Built-in subagents: `general-purpose`, `explore`, `plan`. Each
  has its own context window, prompt and tools, runs in parallel,
  and shows a progress summary in the main thread.
- Custom agents: Markdown files in `.augment/agents/` or
  `~/.augment/agents/`, created through the `/agents` wizard or by
  hand. They replaced personas in 1.x.
- Design roles that pay: an `explore`-style component mapper run
  before a build, and a read-only reviewer with browser tools but
  no edit tool.

## MCP, both directions

- As a client: `mcpServers` in settings (stdio command, or `http`
  / `sse` URL). IDE routes: Easy MCP one-click integrations
  (CircleCI, MongoDB, Redis listed), the Settings MCP section, or
  Import from JSON. CLI: `auggie mcp add <name> --transport http
  --url <url>`, with `--project` writing the shared
  `.augment/settings.json` and `--local` the personal file.
- The docs warn not every MCP server works well with Augment's
  models. Large tool catalogues hide behind automatic discovery
  (`find-tool` / `execute-tool`) unless `disableToolSearch` is
  set — fewer, sharper servers beat a long list.
- As a server: `auggie --mcp` serves `codebase-retrieval` to MCP
  clients such as Claude Code, Codex and Cursor;
  `--mcp-auto-workspace` selects a workspace per request. Quick
  starts exist for Claude Code, Codex, Kilo, Kiro, OpenCode,
  Cursor, Zed and others.

## Cosmos

- Agents run in Augment cloud sandboxes or on self-hosted daemons
  (`auggie login`, then `auggie daemon` in the workspace).
- Triggers: tickets, pull requests, alerts, webhooks, cron;
  integrations include GitHub, Linear, Slack and PagerDuty.
  Experts package a role, environments define the sandbox,
  quality gates pause for human approval.
- `toolPermissions` and hooks from the committed
  `.augment/settings.json` apply to cloud agents — that file is
  the policy surface for unattended design work.
- Compute is billed per hour in 5-minute steps on top of model
  usage; a trigger that fires on every push is a meter, not a
  feature, until its brief and gates are tight.

## Models and dollar usage

- Model choice is open (Claude, GPT, Gemini, Kimi, GLM and
  others); `defaultModel` in settings pins the session default.
- December 2026 pricing shape: Standard $20/month and Business
  $100/month, each up to 50 seats with that amount of usage
  included, Enterprise above; extra usage pay-as-you-go. Usage is
  counted in dollars: LLM tokens at the provider's public API
  list price plus a 40% service fee on the LLM part, Cosmos
  compute per hour. No free plan was listed at the December 2026
  check. Verify current figures before quoting them.
- Design consequence: retrieval precision and brief quality are
  cost controls. A vague prompt retried three times costs more
  than one precise prompt with files, numbers and a screenshot.

## Migration table — older guide says / current reality

| Older guide | Current (2026-12-24) |
| --- | --- |
| Completions and Next Edit are the product | Agent and Chat are the centre; completions/Next Edit deprecated for several individual plans 2026-03-31 |
| Credit-based pricing | Dollar usage allowance, provider list price + 40% service fee, pay-as-you-go top-ups |
| Auggie 0.x, `/config`, personas, long tool names | Auggie 1.x rewrite: `/settings`, custom agents in `.augment/agents/`, short tool names |
| `.augment-guidelines` is the instruction file | Rules in `.augment/rules/` (Always/Auto/Manual), hierarchical `AGENTS.md`/`CLAUDE.md`, guidelines legacy |
| No skills support | agentskills.io skills in `.augment/skills/` (+ `.claude/skills`, `.agents/skills`), `/skill:name` in Auggie, beta modes in VS Code |
| Permissions are an IDE setting | `toolPermissions` enforced by CLI and Cosmos, not the IDE extension |
| Augment is one company's IDE tool | Harness acquired Cosmos, Auggie CLI and Context Engine 2026-10-08; IDE extension future less clear |
