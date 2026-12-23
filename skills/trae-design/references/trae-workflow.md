# TRAE workflow reference

Verified 2026-12-23 against docs.trae.ai (Skills, Rules, Models, MCP,
Privacy mode, Sandbox pages) and 2026 guides reading the official docs
and pricing page. TRAE changes shape often — treat version, model and
price details as a dated snapshot and re-check docs.trae.ai.

## What TRAE is now

- ByteDance's AI development app, styled TRAE by the vendor.
- Two earlier apps, TraeWork (task-oriented agent app) and TraeCode
  (coding side), merged into one TRAE in October 2026 (v3.6.0,
  2026-10-08), with one-click migration of agent data from TraeWork.
- Clients: desktop (full environment), web (no install), mobile
  (agent hub — manage cloud and personal computers, assign tasks,
  watch progress; task status syncs across clients, and an offline
  device hands work to the cloud).
- Editor accepts VS Code extensions; Git workflow; remote development
  over SSH or WSL.
- Workflow features from the merge: Automation for repeatable tasks,
  a Marketplace for plugins and skills, My Artifacts collecting what
  tasks produce (code changes, HTML files, slide decks, documents,
  reports).

## Two windows, two modes

| Surface | Job |
| --- | --- |
| Agent window | Task workspace: several agent tasks at once, across projects and environments, cloud hand-off, code-change review, pull requests |
| IDE window | Editor-centric: VS Code extensions, split-screen editing, terminal, debugging, source control |
| IDE mode (in IDE window) | You lead: read each diff, decide per change |
| SOLO mode (in IDE window) | AI leads: requirement in text or voice, then plan, code generation, testing, preview, change summary; an editable product requirements document is generated along the way |

SOLO launched 2025-07-18 in v2.0.0, reached general availability that
November, grew standalone and mobile forms during 2026, and folded
back into the merged app. Design rule of thumb: IDE mode for judgement
(register, hierarchy, copy), SOLO/cloud for checkable work built to an
agreed brief.

## Agents

- Built-in **Agent**: Builder and Builder with MCP merged into a
  single Agent in May 2026; SOLO Coder became SOLO Agent. Tutorials
  naming Builder are stale.
- **Custom agents**: own prompt, MCP servers and toolsets; callable
  by other agents; shared/imported via links.
- Subagents (beta, Settings > Beta > Subagents): Markdown definitions
  with `name` and `description` frontmatter, optional `model`,
  `tools`, `disallowedTools`, `mcpServers`; tool names are
  Claude-style (`Bash`, `Edit`, `Glob`, `Grep`, `Read`, `Write`,
  `WebFetch`, `WebSearch`, `Skill`, `LSP`, `TodoWrite`,
  `mcp__<server>__<tool>`). Only built-in model IDs are accepted.
  Availability varies by client version — verify in Settings before
  designing a workflow around them.
- Hooks: recent clients read `.trae/hooks.json` as the project tier
  of hook configuration (tool names include `RunCommand`,
  `AskUserQuestion`); older documentation describes no hook system.
  Check your client's version before relying on a hook gate.

## Rules and cross-tool instruction files

- Project rules: `.trae/rules/` Markdown files inside the project
  (nesting supported). Global rules: `~/.trae/user_rules`
  (macOS/Linux), `%userprofile%/.trae/user_rules` (Windows).
- Rules load in full when a chat starts and occupy context
  continuously — keep them to always-on law only.
- `AGENTS.md`: cross-tool convention, placed in the project root by
  hand; read only when **Include AGENTS.md in the context** is on
  (Settings > Rules & Memories). A file created in TRAE is reusable
  in other IDEs that support it.
- `CLAUDE.md` and `CLAUDE.local.md`: compatible; imported when a
  project migrates from Claude Code, then read from the project root
  once enabled. Subdirectory files are not mentioned in the docs —
  check a nested setup before relying on it.
- Memories: Settings > Rules & Memories also holds agent memories;
  keep durable design law in version-controlled rules, not only in
  memory.

## Skills

- Project skills: `.trae/skills/<name>/SKILL.md`. Global skills:
  `~/.trae/skills/`. A flat file under `.trae/rules/` never loads as
  a skill.
- Frontmatter: `name` (matches folder) and `description` (what +
  when). The agent scans descriptions first and loads the full text
  only on a match — progressive disclosure that cuts context use.
- Skills vs rules: rules always load; skills load on demand.
  Skills vs MCP: skills describe how; MCP servers provide tools.
- Marketplace installs skills (data analysis, UI design, development
  tools categories); local skills can be uploaded; manual invocation
  is supported. Docs also describe an `.agents` skill directory.
- Commands: project slash commands under `.trae/commands/` (read up
  to three directories deep) for repeatable task prompts.

## Models and the usage balance

Plans (pricing page, checked 2026-12): Free $0, Pro $20/month,
Pro+ $60, Ultra $200; yearly billing marked "Save 17%".

| Plan | Included usage | Autocomplete | Concurrent cloud tasks | Queue |
| --- | --- | --- | --- | --- |
| Free | limited, one-time, Auto mode only | 5,000/month | 2 | standard |
| Pro | $20 | unlimited | 10 | fast |
| Pro+ | $60 | unlimited | 15 | fast |
| Ultra | $200 | unlimited | 20 | fast |

- Usage is a dollar-denominated balance consumed as tokens are
  processed; model, prompt complexity and context size set the cost
  per request. Paid balances refresh each subscription period; the
  Free allowance does not reset monthly. No pay-as-you-go top-up is
  listed — past the balance, upgrade or bring your own key.
- Failed requests on TRAE/provider side are not charged; a complete
  response lost to a local network/device interruption may be.
- Built-in models are multi-vendor (GPT family, Gemini, Kimi, GLM,
  DeepSeek, MiniMax, ByteDance Seed) with public per-million-token
  rates; the U.S. table is shorter than the non-U.S. table. No
  Claude model appears in either built-in table.
- Custom models: Settings > Models > Add Model — preset provider
  with an API key, or a custom model with API format (OpenAI Chat
  Completions or Anthropic Messages), request URL, model ID, display
  name and key. Claude runs this way, billed to your Anthropic
  account. A Model Series preset applies tuned prompts and
  hyperparameters for that family.
- Auto mode picks the model for you; Free is Auto-only, paid plans
  add manual choice from the chat input.

## MCP

- Agents are MCP clients. Servers come from TRAE's marketplace
  (one-click install links supported) or manual JSON configuration.
- Project config: `.trae/mcp.json` with a root `mcpServers` map,
  loaded only after **Project MCP** is enabled under Settings > MCP
  (one switch covers the whole file; no per-server `disabled` key).
- Stdio server: `command` (required), `args`, `env`. HTTP server:
  `url` (required, HTTP/HTTPS), `headers`. Transport type is inferred
  from `command` vs `url`; stdio, SSE and Streamable HTTP are read.
- Custom agents carry their own MCP server sets, so a design
  reviewer agent can hold a browser server the builder never sees.
- Keep secrets in environment variables, not literal values in a
  committed config.

## CUE

Completion feature: code completion, chained completion, multi-line
edits, next-edit prediction and navigation, smart imports, smart
renaming. Docs name Python, TypeScript and Go projects; do not assume
coverage for other languages. Free plan caps autocomplete at
5,000/month; paid plans are unlimited.

## Sandbox and permission approval

- Sandbox runs agent commands in a restricted environment with
  file-access controls and high-risk command blocking: macOS,
  Windows including remote WSL 2, Linux (Debian 10+, Ubuntu 20.04+)
  via Remote SSH and bubblewrap.
- Per-user config `~/.trae/sandbox.json`
  (`%USERPROFILE%\.trae\sandbox.json` on Windows): `readWrite` and
  `readOnly` paths plus network policy. Read-only wins on overlap;
  the longer, more precise path takes priority. Allowlisted command
  prefixes bypass the sandbox — keep the list short.
- Permission approval presets: **Manual Approval** (sandbox on,
  dangerous-command interception and file protection on, user
  confirms each operation), **Auto Approval** (same protections, an
  LLM Guardian evaluates), **Full Access**. Custom modes and global
  policies live in `~/.trae/permission/work/global.json` (sandbox
  policy, decision maker, scene/command/MCP rules); remote SSH/WSL
  devices are configured separately. MCP tool auto-execution can be
  switched to manual approval there.

## Privacy mode

- Opt-in, off by default: Settings > Account > Privacy Mode switch,
  active only while logged in.
- Without it, chat interactions including related code snippets and
  AI-generated outputs may be used for analytics, product
  improvement and model training. With it, they are not.
- Codebase files are not used for those purposes regardless.
  Codebase indexing temporarily uploads files to compute embeddings,
  then permanently deletes the plaintext; indexing is being phased
  out and may not be available to all users.
- Once a request reaches a model provider (including a custom model
  on your own key), that provider's terms govern it.

## Open-source Trae Agent (separate)

`bytedance/trae-agent` on GitHub is an MIT-licensed LLM-based CLI
agent for software engineering tasks — a research-style terminal
agent, not the TRAE app. It unlocks no app plans or models; compare
it with other open-source terminal agents, not with the desktop app.

## Migration table — older guide says / current TRAE

| Older guide | Current |
| --- | --- |
| Free IDE, unlimited models | Dollar usage balance; Free is a one-time trial allowance, Auto only |
| Builder / Builder with MCP agents | Single built-in Agent (merged May 2026) |
| SOLO Coder | SOLO Agent; SOLO mode inside the IDE window |
| TraeWork and TraeCode as separate apps | One TRAE, Agent + IDE windows, desktop/web/mobile (Oct 2026) |
| Claude in the built-in model list | No built-in Claude; custom model with your own Anthropic key |
| Rules only in `.trae/rules/` | Plus `AGENTS.md` (opt-in setting) and `CLAUDE.md` compatibility |
| No skills / rules only | Native `SKILL.md` skills in `.trae/skills/`, Marketplace installs |
| Editor with a chat panel | Agent window for parallel/cloud tasks beside the IDE window |
