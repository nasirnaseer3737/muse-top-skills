# Muse Top Skills

Design skills for AI agents, built from studying the best websites on the
internet — one skill at a time, in the open **Agent Skills** standard
(`SKILL.md` + frontmatter). The same skill folder works in Google
AntiGravity, Claude Code, Cursor, Codex and other agents that read the
standard.

All design skills are grounded in a full live study of awwwards.com
templates on 2026-12-02 — all 24 categories on
`awwwards.com/websites/templates/`, 11 platforms and 593 products on
`market/category/digital-product` (Agency, Portfolio, E-commerce,
SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume,
Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events,
Education, Technology, Health, Multipurpose) plus 2026 SOTD winners. See
`skills/claude-design/references/awwwards-templates.md` (21 sections)
for the catalogue.

## Skills

| Skill | What it does | Status |
| --- | --- | --- |
| [antigravity-design](skills/antigravity-design) | Designs modern, high-converting websites and landing pages — layout, typography, colour, spacing, motion, responsive + accessibility checks (AntiGravity workflow: artifacts + browser preview) | ✅ 2026-12-02, v2.0.0 — Awwwards templates study added |
| [claude-design](skills/claude-design) | Same Awwwards-template design system, with a Claude Code workflow (edit real project files, verify in the browser) | ✅ 2026-12-02 |
| [cursor-design](skills/cursor-design) | Same Awwwards-template design system, with a Cursor workflow (design rules in `.cursor/rules`, Agent mode in real files, Cmd+K inline edits, visual check in the built-in browser) | ✅ 2026-12-04 |
| [figma-design](skills/figma-design) | Same Awwwards-template design system, with a Figma workflow (variables as design tokens, components with properties, auto layout, prototyping, Dev Mode handoff) | ✅ 2026-12-05 |
| [framer-design](skills/framer-design) | Same Awwwards-template design system, with a Framer workflow (design agent + canvas refine, stacks and grids, components with variants, minimum-width breakpoints, appear effects, CMS collections, one-click publish) | ✅ 2026-12-06 |
| [webflow-design](skills/webflow-design) | Same Awwwards-template design system, with a Webflow workflow (visual CSS: classes and combo classes, flexbox and grid, desktop-first breakpoint cascade, components with properties and slots, CMS collections, GSAP-powered interactions, Webflow AI, page branching and publish) | ✅ 2026-12-07 |
| VS Code-style design skill | _next — 2026-12-08_ | ⏳ |
| [vscode-design](skills/vscode-design) | Same Awwwards-template design system, with a VS Code workflow (Copilot Agent mode editing real HTML/CSS/JS files, Agent Skills in `.github/skills`, custom instructions and reusable prompts, model and harness choice, Live Preview, workspace settings and tasks) | ✅ 2026-12-08 |
| [gemini-design](skills/gemini-design) | Same Awwwards-template design system, with a Gemini CLI workflow (open-source terminal agent: GEMINI.md project memory, Agent Skills in `.gemini/skills`, custom `.toml` commands, subagents, MCP servers, headless `-p` scripting, checkpointing and sandboxing — Code Assist Standard/Enterprise; free/Pro/Ultra users moved to Antigravity CLI, June 2026) | ✅ 2026-12-09 |
| [codex-design](skills/codex-design) | Same Awwwards-template design system, with a Codex workflow (OpenAI's terminal agent: AGENTS.md project memory, skills in .agents/skills, $codex-design invocation, sandbox and approval modes, codex exec headless runs, MCP servers in config.toml, /review and /init, agents/openai.yaml) | ✅ 2026-12-10 |
| [windsurf-design](skills/windsurf-design) | Same Awwwards-template design system, with a Windsurf / Devin Desktop workflow (Windsurf renamed Devin Desktop June 2026, Cascade removed Sept 2026 — Devin Local agent in Normal/Plan/Ask modes, AGENTS.md + .devin/rules, skills in .devin/skills or .agents/skills with legacy .windsurf paths still read, Tab autocomplete, MCP in .devin/mcp_config.json, worktrees for parallel design passes, Cascade migration) | ✅ 2026-12-11 |
| [zed-design](skills/zed-design) | Same Awwwards-template design system, with a Zed workflow (Agent Panel threads with @-context, Write/Ask/Minimal profiles, AGENTS.md instructions with first-match precedence, skills in .agents/skills since v1.4 replaced the Rules Library, MCP context servers, External Agents such as Claude and Codex over ACP, Inline Assistant, Edit Prediction) | ✅ 2026-12-12 |
| [jetbrains-design](skills/jetbrains-design) | Same Awwwards-template design system, with a JetBrains workflow (Junie agent in JetBrains Air inside WebStorm/PhpStorm/IntelliJ IDEA and Junie CLI — standalone Junie plugin retired Dec 2026, guidelines in .junie/AGENTS.md or root AGENTS.md, skills in .junie/skills or .agents/skills, Ask/Code/Plan modes, Action Allowlist instead of Brave mode, MCP in .junie/mcp/mcp.json, AI Assistant for in-editor help) | ✅ 2026-12-13 |
| [opencode-design](skills/opencode-design) | Same Awwwards-template design system, with an OpenCode workflow (open-source terminal/desktop/web agent, OpenCode 2 current with V1 still documented — Build and Plan agents switched with Tab, AGENTS.md with CLAUDE.md fallback, skills in .opencode/skills plus .claude/skills and .agents/skills compatibility, opencode.json permissions in V1 and V2 formats, custom agents and commands in .opencode/, MCP servers, JS/TS plugins, opencode run headless) | ✅ 2026-12-14 |
| [aider-design](skills/aider-design) | Same Awwwards-template design system, with an Aider workflow (open-source terminal pair programmer with no native Agent Skills, AGENTS.md or MCP — this SKILL.md loads read-only via --read or read: in .aider.conf.yml beside CONVENTIONS.md; code/ask/architect/help chat modes, explicit /add and /read-only file scoping over a tree-sitter repo map, auto-commits with /diff and /undo, edit formats, lint/test loops, watch-files AI comments, images, /web and voice) | ✅ 2026-12-15 |
| [cline-design](skills/cline-design) | Same Awwwards-template design system, with a Cline workflow (open-source agent in VS Code/JetBrains/CLI/desktop — Plan mode to agree the design, Act mode to build it, per-step approval with auto-approve categories and YOLO warnings, shadow-git checkpoints with Compare/Restore, skills in .cline/skills, always-on rules in .clinerules, workflows, @-mentions, MCP servers, Memory Bank) | ✅ 2026-12-16 |
| [roo-code-design](skills/roo-code-design) | Same Awwwards-template design system, with a Roo Code workflow (modes as permission sets — Architect plans in Markdown only, Code builds, Ask reviews read-only, Debug traces, Orchestrator delegates; custom design mode in .roomodes with file-regex edit limits, rules in .roo/rules and .roo/rules-{slug}, skills in .roo/skills, auto-approve categories with command allow/deny lists, shadow-git checkpoints, .rooignore, MCP in .roo/mcp.json — Roo Code shut down 2026-05-15 at v3.54.0, so the skill serves frozen installs and the Zoo Code fork, with Kilo Code and Cline migration paths) | ✅ 2026-12-17 |
| [kilo-code-design](skills/kilo-code-design) | Same Awwwards-template design system, with a Kilo Code workflow (MIT agent for VS Code/JetBrains/CLI on an OpenCode-fork core — legacy Roo-derived extension end-of-life 2026-07-31; agents not modes: Plan writes only .kilo/plans, Code builds, Ask read-only, Debug traces, Orchestrator deprecated for task subagents; custom design agent in .kilo/agents, rules via instructions in kilo.jsonc + AGENTS.md, skills in .kilo/skills, per-tool allow/ask/deny permissions with permissive defaults, doom-loop guard, snapshots, Agent Manager worktrees, MCP under the mcp key in kilo.jsonc, 500+ models or BYOK) | ✅ 2026-12-18 |
| [continue-design](skills/continue-design) | Same Awwwards-template design system, with a Continue workflow (Apache-2.0 assistant for VS Code/JetBrains/cn CLI — acquired by Cursor June 2026, final 2.0.0/CLI 1.5.47, repo read-only, Hub gone so local config.yaml with your own keys only; no native SKILL.md discovery, so the skill loads as a glob-scoped .continue/rules file, a prompt, or cn --rule; Chat no tools / Plan read-only / Agent per-tool permission, models split by role, rules with globs/alwaysApply, AGENTS.md always-on, context providers, MCP in .continue/mcpServers, allow/ask/exclude tool policies with the headless Bash trap, cn check agents in .continue/agents) | ✅ 2026-12-19 |
| [amp-design](skills/amp-design) | Same Awwwards-template design system, with an Amp workflow (hosted agent from ampcode.com, spun out of Sourcegraph Dec 2025 — shareable threads with URLs, model selector with Staff Pick replacing the Dial and smart/rush/deep modes, AGENTS.md always-on with subtree files and glob-scoped mentions, native skills in .agents/skills with eleven-source precedence where global folders beat the project, hosted personal/workspace skill repositories, user vs workspace settings with sensitive keys ignored in workspace files, tools run without asking so bounds come from amp.tools.disable, amp.mcpPermissions and tool.call policy plugins, MCP bundled in skills with tools hidden until load, orbs and runners, execute mode amp -x / amp -ox) | ✅ 2026-12-20 |
| [goose-design](skills/goose-design) | Same Awwwards-template design system, with a goose workflow (open-source local agent founded by Block, donated to the Agentic AI Foundation April 2026 — desktop/CLI/API, any provider or local model plus ACP subscription wrapping, AGENTS.md + .goosehints context files, native skills in .agents/skills with .goose/.claude backward compatibility, MCP extensions in config.yaml, four permission modes with autonomous as default and subagents gated to it, YAML recipes to run/share/schedule, headless goose run, goose review with .agents/checks) | ✅ 2026-12-21 |
| [kiro-design](skills/kiro-design) | Same Awwwards-template design system, with a Kiro workflow (AWS spec-driven IDE/CLI/web on one ACP harness — requirements/design/tasks specs in .kiro/specs with EARS criteria, Requirements-First/Design-First/bugfix/Quick Spec, steering in .kiro/steering with always/fileMatch/manual/auto inclusion + AGENTS.md, hooks in .kiro/hooks on file/tool/spec-task events, skills in .kiro/skills, powers bundling skills + MCP, MCP in .kiro/settings/mcp.json, Supervised vs Autopilot, checkpoints covering agent file-tool edits only, custom agents, capability permissions deny > ask > allow) | ✅ 2026-12-22 |
| [trae-design](skills/trae-design) | Same Awwwards-template design system, with a TRAE workflow (ByteDance agent-first app merged from TraeWork + TraeCode Oct 2026 — Agent window for parallel/cloud tasks, IDE window with IDE mode and SOLO mode, built-in Agent plus custom agents, rules in .trae/rules with AGENTS.md opt-in and CLAUDE.md compatibility, skills in .trae/skills, MCP in .trae/mcp.json, CUE completion, sandbox + permission approval presets, opt-in Privacy mode, dollar usage balance with no built-in Claude model) | ✅ 2026-12-23 |
| [augment-design](skills/augment-design) | Same Awwwards-template design system, with an Augment Code workflow (Context Engine cloud index respecting .gitignore/.augmentignore, VS Code/JetBrains Agent, Agent Auto and Chat modes with checkpoints, Auggie CLI 1.x with /skill:name invocation and skills precedence ~/.augment/skills over workspace, rules Always/Manual/Auto in .augment/rules with hierarchical AGENTS.md/CLAUDE.md and character budgets, toolPermissions most-restrictive-wins enforced by CLI and Cosmos not the IDE, hooks, subagents and custom agents, MCP both directions including auggie --mcp codebase-retrieval, Cosmos triggers, dollar usage with 40% service fee, Harness acquisition Oct 2026) | ✅ 2026-12-24 |
| [tabnine-design](skills/tabnine-design) | Same Awwwards-template design system, with a Tabnine workflow (enterprise Agent/Chat/completions in VS Code/JetBrains/Eclipse/Visual Studio, guidelines in .tabnine/guidelines with Admin Console override and Coaching Guidelines, skills in .tabnine/skills, IDE Agent ignoring AGENTS.md, MCP in .tabnine/mcp_servers.json under admin governance, Context Engine over connected repos, provenance/attribution checks, SaaS/VPC/on-prem/air-gapped deployment, no published price since Tricentis acquisition July 2026, legacy CLI deprecated after 2026-12-31 replaced by OpenCode-based distribution with provider locked to Tabnine) | ✅ 2026-12-25 |
| [cody-design](skills/cody-design) | Same Awwwards-template design system, with a Sourcegraph Cody workflow (Enterprise-only, end of life 2027-01-31 — chat and Quick Edit/Chat Panel Edit in VS Code/JetBrains, @-mention and agentic context across repositories, Prompt Library prompts instead of native skills, local MCP tools via cody.mcpServers, context filters, BYOK model configuration, export and migration to Deep Search, the Sourcegraph MCP server or another agent) | ✅ 2026-12-26 |
| Factory-style design skill | _next — 2026-12-27_ | ⏳ |

## Install

Pick the folder for your tool and copy the skill folder there (or use
`npx skills add nasirnaseer3737/muse-top-skills -a <agent>`).

| Tool | Workspace scope | Global scope |
| --- | --- | --- |
| AntiGravity | `<workspace>/.agents/skills/` | `~/.gemini/antigravity/skills/` (or `~/.gemini/config/skills/`) |
| Claude Code | `<project>/.claude/skills/` | `~/.claude/skills/` |
| Cursor | `<project>/.cursor/skills/` (or `.agents/skills/`) | `~/.cursor/skills/` (or `~/.agents/skills/`) |
| Devin Desktop (Windsurf) | `<project>/.devin/skills/` (or `.agents/skills/`, legacy `.windsurf/skills/`) | `~/.config/devin/skills/` (or `~/.agents/skills/`) |
| Codex | `<project>/.agents/skills/` | `~/.agents/skills/` |
| Zed | `<project>/.agents/skills/` | `~/.agents/skills/` |
| JetBrains (Junie in Air / Junie CLI) | `<project>/.junie/skills/` (or `.agents/skills/`) | `~/.junie/skills/` (or `~/.agents/skills/`) |
| OpenCode | `<project>/.opencode/skills/` (or `.agents/skills/`, `.claude/skills/`) | `~/.config/opencode/skills/` (or `~/.agents/skills/`, `~/.claude/skills/`) |
| Cline | `<project>/.cline/skills/` (or `.clinerules/skills/`, `.claude/skills/`) | `~/.cline/skills/` |
| Roo Code / Zoo Code | `<project>/.roo/skills/` (or `.agents/skills/`) | `~/.roo/skills/` (or `~/.agents/skills/`) |
| Kilo Code | `<project>/.kilo/skills/` (or `.agents/skills/`) | `~/.kilo/skills/` (or `~/.agents/skills/`) |
| Aider | no skills folder — load read-only: `aider --read path/to/aider-design/SKILL.md` | or list it under `read:` in `.aider.conf.yml` (repo root or home) |
| Continue | no native skills folder — copy the skill body into `.continue/rules/` as a glob-scoped rule, or `cn --rule path/to/continue-design/SKILL.md` | rules/prompts in `~/.continue/config.yaml` |
| Amp | `<project>/.agents/skills/` (or hosted workspace skills repository) | `~/.config/agents/skills/` (or `~/.agents/skills/`, hosted personal skills repository) |
| goose | `<project>/.agents/skills/` (also `.goose/skills/`, `.claude/skills/`) | `~/.agents/skills/` (also `~/.claude/skills/`) |
| Kiro | `<project>/.kiro/skills/` | `~/.kiro/skills/` |
| TRAE | `<project>/.trae/skills/` | `~/.trae/skills/` |
| Augment / Auggie | `<workspace>/.augment/skills/` (also `.claude/skills/`, `.agents/skills/`) | `~/.augment/skills/` (highest precedence) |
| Tabnine | `<project>/.tabnine/skills/` (guidelines in `.tabnine/guidelines/`) | `~/.tabnine/skills/` (guidelines in `~/.tabnine/guidelines/`, Admin Console may override) |
| Cody | no native skills folder — save the procedure as a Prompt Library prompt, or `@`-mention `SKILL.md` in chat | Prompt Library (instance-wide, export before 2027-01-31) |

The agent picks the skill up by its `description` — no manual trigger
needed. Ask it to design a website and the skill loads on its own.

## How skills are built

1. Study the best sites in the niche (Awwwards winners first, then the
   niche's best commercial sites).
2. Distil what actually works into steps, numbers and checklists — not
   vague advice.
3. Ship the skill with its references and any helper scripts, and verify
   the files are clean plain text on GitHub.

## Licence

MIT — use them, fork them, improve them.
