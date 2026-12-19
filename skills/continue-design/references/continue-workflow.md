# Continue Workflow Reference

Verified 2026-12-19 against the Continue docs (docs.continue.dev, still
online), the final-release record, and 2026 guides reading the frozen
source. Where the docs and the final code disagree, this file says so and
follows the code.

## Status: acquired, final release, local only

- Continue was acquired by Cursor in June 2026. The home page is now a
  notice headed "Continue has joined Cursor"; the open-source codebase
  remains available under Apache-2.0.
- Final releases, June 2026: VS Code extension and JetBrains plugin
  2.0.0 (2.1.0 exists only as a pre-release), CLI `@continuedev/cli`
  1.5.47 on npm. The `continuedev/continue` repository is read-only and
  no longer maintained; only documentation commits followed the final
  release.
- The final release removed anonymous telemetry and pulled out
  authentication. The Continue Hub and accounts are gone:
  `hub.continue.dev` no longer resolves and `cn login` was removed,
  although the docs quickstart still tells you to run it.
- Consequence: everything is local configuration with your own model
  keys. No Hub blocks, no hosted checks, no account sync, no fixes, no
  security updates, and models released after June 2026 are untested
  with the frozen code. The final README recommends the CLI over the
  JetBrains plugin.

## Install

```text
VS Code:    code --install-extension Continue.continue   (Marketplace / Open VSX)
JetBrains:  Settings > Plugins > Marketplace > "Continue"  (CLI recommended instead)
CLI:        npm install -g @continuedev/cli               (Node.js 20+, command: cn)
```

The first interactive `cn` run asks for an Anthropic API key and writes
`~/.continue/config.yaml` with two Claude entries, the key stored as a
plain `apiKey` value and the file set to mode 600. The prompt does not
hide what you type. Writing the config yourself with `${{ secrets.NAME }}`
references and a `.env` file avoids both. `CONTINUE_GLOBAL_DIR` moves the
whole `~/.continue` folder; `/config` switches between local configs
inside a session.

## config.yaml — the one file that matters

User-level: `~/.continue/config.yaml`
(`%USERPROFILE%\.continue\config.yaml` on Windows). `config.json` is the
deprecated predecessor. Every config needs `name`, `version` and
`schema: v1`; top-level keys include `models`, `context`, `rules`,
`prompts`, `docs`, `mcpServers` and `data`. YAML anchors need a
`%YAML 1.1` header.

```yaml
name: Team Config
version: 1.0.0
schema: v1
models:
  - name: Claude Sonnet
    provider: anthropic
    model: claude-sonnet-4-6
    apiKey: ${{ secrets.ANTHROPIC_API_KEY }}
    roles: [chat, edit, apply]
  - name: Codestral
    provider: mistral
    model: codestral-latest
    apiKey: ${{ secrets.CODESTRAL_API_KEY }}
    roles: [autocomplete]
    autocompleteOptions:
      debounceDelay: 250
  - name: Local Qwen
    provider: ollama
    model: qwen2.5-coder:7b
    roles: [chat, edit]
  - name: Internal gateway
    provider: openai
    model: qwen3-coder-30b
    apiBase: http://llm.internal:8000/v1
    apiKey: ${{ secrets.GATEWAY_API_KEY }}
    capabilities: [tool_use]
context:
  - provider: file
  - provider: code
  - provider: diff
  - provider: terminal
  - provider: open
  - provider: currentFile
rules:
  - Give concise responses
prompts:
  - name: responsive-check
    description: Run the responsive and accessibility checklist
    prompt: |
      Check this page at 390px, 768px and 1440px...
```

### Model roles

| Role | Used for |
| --- | --- |
| `chat` | Chat, Plan and Agent conversations |
| `edit` | Inline Edit (Cmd/Ctrl+I) |
| `apply` | Applying a suggested edit to the file |
| `autocomplete` | Tab autocomplete — small, fast models only |
| `embed` | Embeddings |
| `rerank` | Reranking retrieved context |
| `summarize` | Conversation summarisation |

Without `roles`, a model gets chat, edit, apply and summarize. Agent and
Plan modes need tool calling: detected automatically for most models, but
a self-hosted or gateway model may need `capabilities: [tool_use]`, or
the modes show as not supported. A model without tool support works only
in Chat and Edit.

### Secrets

`${{ secrets.NAME }}` resolves in this order: `.env` at the workspace
root, `.continue/.env` in the workspace, `~/.continue/.env`, then process
environment variables. The IDE extensions cannot read shell-exported
variables — use a `.env` file there and restart the editor after changing
a secret. The CLI reads both. Warning: a project whose own `.env` defines
the same name for the app hands that key to Continue ahead of yours.

### config.json migration

`tabAutocompleteModel` became a model with `roles: [autocomplete]`;
`contextProviders` became `context`; `customCommands` became `prompts`;
`systemMessage` became the `rules` array; `slashCommands` has no
`config.yaml` equivalent.

## The three modes are permission profiles

| Mode | Tools | Design use |
| --- | --- | --- |
| Chat | none | Argue register, structure, tokens — nothing can change |
| Plan | read-only | Explore existing styles/components, agree the file plan |
| Agent | all, asks per tool call by default | Build one section per task, approve each diff |

Cycle modes with Cmd/Ctrl+. in the IDE. Open the panel with Cmd/Ctrl+L
(VS Code) or Cmd/Ctrl+J (JetBrains). Inline Edit is Cmd/Ctrl+I on a
selection; tab autocomplete accepts with Tab. In the CLI, Shift+Tab
switches modes and `--readonly` / `--auto` set them at launch.

## Rules: .continue/rules

Markdown files in `.continue/rules/` at the workspace top level apply to
everyone who opens the project. They load in lexicographical order —
number them (`01-general.md`, `02-design.md`). YAML rule files still work;
Markdown is recommended.

```markdown
---
name: Design system
globs: ["**/*.css", "**/*.html", "**/*.tsx"]
alwaysApply: false
description: Use when touching styles or markup
---

- Colours, type sizes and spacing come from CSS custom properties.
- One accent colour, reserved for the primary CTA.
```

Frontmatter fields: `name`, `globs` (attach only when matching files are
in context), `regex`, `alwaysApply`, `description` (with
`alwaysApply: false`, Agent mode may pull the rule in when the task
matches). Rules are concatenated into the system message for Chat, Edit
and Agent requests — not autocomplete or apply. Inline `rules:` strings
in `config.yaml` work too; `uses: owner/name` Hub references and
`uses: file://...` local references exist, but Hub references died with
the Hub. Agent mode's `create_rule_block` tool can draft a rule file from
the conversation.

`AGENTS.md` family: Continue loads the first of `AGENTS.md`, `AGENT.md`,
`CLAUDE.md` at the workspace root as an always-on rule alongside
`.continue/rules/` (merged September 2025, never documented); the CLI
reads `AGENTS.md`, `AGENT.md`, `CLAUDE.md`, `CODEX.md` from the working
directory, first found. Both sources are additive — neither overrides the
other.

There is no confirmed native Agent Skills (`SKILL.md`) discovery in
Continue core. To use a skill, copy its body into a glob-scoped rule file,
wrap it as a prompt, or pass it to the CLI with `cn --rule`.

## Prompts: slash commands

Prompts defined under `prompts:` in `config.yaml` or as files in
`.continue/prompts/` appear as slash commands in the chat input. Use them
for repeatable procedures: a responsive-check pass, a contrast audit, a
section scaffold. One prompt, one procedure; constraints belong in rules.

## Context providers

`@File`, `@Code` (symbol), `@Git Diff`, `@Terminal`, `@Current File`,
`@Open Files` put exact material in front of the model; the `context:`
key in `config.yaml` chooses which providers exist. `@Codebase`,
`@Folder` and `@Docs` indexing are deprecated — Agent mode explores the
repository with its own tools, and durable project knowledge belongs in
rule files.

## MCP servers

Declared under `mcpServers:` in `config.yaml` or as files in
`.continue/mcpServers/` (each with `name`, `version`, `schema: v1`):

```yaml
# .continue/mcpServers/playwright.yaml
name: Playwright MCP
version: 1.0.0
schema: v1
mcpServers:
  - name: Browser
    command: npx
    args: ["@playwright/mcp@latest"]
```

`type` is `stdio` (with `command`), `sse` or `streamable-http` (with
`url`). Servers run in Agent mode under the same allow/ask/exclude tool
policies. Every enabled server adds its tool definitions to every Agent
request — disable unused servers to cut cost. A browser server is the
closest Continue gets to visual verification; it does not replace looking
at the page yourself.

## Tool policies and the headless trap

Every tool is `allow` (runs automatically), `ask` (prompts first, TUI/IDE
only) or `exclude` (hidden from the agent). Read-only tools (`Read`,
`List`, `Search`, `Fetch`, `Diff`, `AskQuestion`, `Checklist`, `Status`)
default to `allow`; `Edit`, `MultiEdit`, `Write` and `Bash` default to
`ask`. Persistent policies live in `~/.continue/permissions.yaml` and
accept argument patterns:

```yaml
# ~/.continue/permissions.yaml
allow:
  - Read(*)
  - Write(**/*.css)
ask:
  - Bash
exclude: []
```

Priority: mode policies (`--auto`, `--readonly`) override everything,
then CLI flags (`--allow`, `--ask`, `--exclude`), then `permissions.yaml`.
`--auto` allows every tool without prompting. `--readonly` (plan mode)
excludes file-writing tools but allows reads and `Bash` — it is not
read-only for anything a shell command can change, and the source carries
a "TODO address bash read only concerns" note. Both are absolute
overrides that ignore flags and `permissions.yaml`.

Headless (`cn -p`): the docs say `ask` tools are excluded because nobody
can approve them. The final CLI source does the opposite for `Bash` and
MCP tools — they are auto-allowed headless, while file-writing tools are
added only with `--allow` (or `--auto`). Plan every headless run as if
the source is right:

```bash
cn -p "List the TODOs in src/" --exclude Bash
cn -p "Fix the spacing scale in src/" --allow Write --allow Edit --allow MultiEdit --exclude Bash
```

The edit tool is `MultiEdit` when the model name contains claude, gpt,
gemini, qwen, llama, mistral, kimi or grok, and `Edit` otherwise — allow
both. Run as an ordinary user, never root; whatever the agent runs, it
runs as you.

## The cn CLI

```bash
cn                                   # interactive session in the current directory
cn --config ./team-config.yaml       # use another config file
cn --rule ./docs/style.md --rule "Never touch the migrations folder"
cn --readonly                        # plan mode: no file-writing tools, Bash still allowed
cn --resume                          # continue the last session; cn ls lists sessions
cn -p "Summarize what src/hero.css does" --exclude Bash
cn -p "List the TODO comments in src/" --format json --exclude Bash
```

Quirks of the frozen 1.5.47: with a prompt argument, piped stdin is
ignored; when the prompt itself is piped, `-p` must come last or it stops
with "A prompt is required"; `--silent` strips think tags; `--format
json` wraps a plain-text answer as `{"response": ..., "status":
"success"}`. Agent-written commit messages carry a Continue signature
unless `CONTINUE_CLI_DISABLE_COMMIT_SIGNATURE` is set.

## cn check: agents over the diff

`cn check` runs AI checks against your working-tree or branch diff. Local
checks are Markdown agents in `.continue/agents/*.md`; Hub-configured
checks and hub slugs died with the Hub.

```bash
cn check                                             # all local agents
cn check --agent .continue/agents/design-review.md   # one agent
cn check --base develop --format json
cn check --patch | git apply                         # suggested fixes as a patch
cn check --fix                                       # apply fixes directly
cn check --fail-fast                                 # sequential, stop at first failure
```

Each check computes the diff against the base branch, runs in an isolated
temporary worktree with full tool access, and reports pass/fail. Checks
run in parallel by default. A design-review agent that flags hard-coded
colours, off-scale spacing, missing alt text and multiple H1s turns this
skill's checklist into a gate. Because check agents run with full tool
access, treat `.continue/agents/` files from untrusted repos like code.

## Costs and privacy

The software is free (Apache-2.0); you pay model providers directly, or
nothing with local Ollama/LM Studio models, in which case code never
leaves the machine. With a hosted provider, every prompt and attached
file goes to that provider. There is no Continue account, billing or
telemetry in the final release. The cost levers are model choice per role
(cheap autocomplete, strong chat), context discipline (`@File` over
whole-folder dumps) and disabling unused MCP servers.

## Migration table

| Continue (final) | Maintained equivalent |
| --- | --- |
| `.continue/rules/*.md` (globs, alwaysApply) | `.cursor/rules`, `.clinerules/`, `.roo/rules`, `.kilo/rules` via `instructions` |
| `AGENTS.md` always-on rule | Same file, read by Codex, Cursor, Kilo, Zed, OpenCode and others |
| Chat / Plan / Agent modes | Plan/Act (Cline), Plan/Code/Ask agents (Kilo), Architect/Code/Ask modes (Roo, also frozen) |
| `config.yaml` models by role | Provider settings + per-agent model pins (Kilo, OpenCode, Cline) |
| Prompts as slash commands | Workflows (Cline), custom commands (OpenCode, Kilo) |
| `.continue/agents/*.md` + `cn check` | CI agents / headless runs (`kilo run`, `opencode run`, `cn`-style checks in your CI) |
| `permissions.yaml` allow/ask/exclude | Per-tool permissions (Kilo, OpenCode), auto-approve categories (Cline) |
| This skill as a rule/prompt | Native `SKILL.md` in `.agents/skills` or the tool's skills folder |

Keep `AGENTS.md` and the design tokens as the portable layer, and the
move to a maintained agent is a config translation, not a rewrite.
