# Cody workflow — verified 2026-12-26

Sourcegraph Cody is an editor assistant whose differentiator was never the
chat box; it was Sourcegraph's index behind it — code search, symbols and
usage patterns pulled from local and remote repositories into every answer.
That context layer is exactly what survives Cody itself, so this file covers
both using Cody in its final weeks and leaving it without losing the design
system.

## Status: end of life 31 January 2027

- **9 November 2026** — Sourcegraph announced Cody reaches end of life on
  **31 January 2027**, for every remaining tier, Enterprise included
  ("Sunsetting Sourcegraph Cody and building the future of code
  intelligence", sourcegraph.com/blog).
- **23 July 2025** — Cody Free and Cody Pro were withdrawn, and Cody was
  removed from Enterprise Starter. Since then Cody has been Enterprise-only;
  there is no self-serve tier to start on today.
- **February 2026 (Sourcegraph 7.0)** — Cody Web and Search Notebooks were
  removed; the remaining Cody surfaces are the editor extensions and CLI.
- **What stays:** Sourcegraph itself — Code Search and the deterministic
  code graph, Deep Search and Code Finder (agentic search), the Sourcegraph
  MCP server, CLI and APIs, and Agentic Batch Changes.
- **Sourcegraph's own migration line:** Deep Search and the MCP integrations
  "can support many" code-understanding workflows through the agents teams
  already use, but "aren't one-for-one replacements for every Cody
  capability". Customers are told to contact their account team. Treat
  31 January 2027 as a hard stop unless your account team says otherwise in
  writing — as of 24 December 2026 neither the Cody docs landing page nor
  the VS Code Marketplace listing mentioned the end date, so the product UI
  will not warn you.
- **Amp is not Cody.** Amp began at Sourcegraph, spun out as an independent
  company in December 2025, and is unaffected by the sunset. It dropped tab
  completion in January 2026 and its editor extensions in March 2026, so it
  does not refill Cody's editor seat either (see the amp-design skill).

Practical consequence for design work: do not build new process on Cody.
Use it while the seat exists, keep every durable artefact — brief, tokens,
prompts — in files you own, and plan the move before January.

## Surfaces

| Surface | What it does | Design use |
| --- | --- | --- |
| Chat | Context-aware answers; open file + repository by default, `@` adds files, symbols, remote repositories, web URLs | Find existing components/tokens, critique a section, plan before editing |
| Quick Edit (Alt+K) | Focused edit on a selection without leaving the editor; range, model and `@` context configurable; Accept / Undo / Retry / Show Diff lenses | One component, one section, one breakpoint fix at a time |
| Chat Panel Edit mode | Edits requested through chat, with a conversational record | Larger section builds where the reasoning trail matters |
| Autocomplete | Single- and multi-line suggestions as you type | Finishing CSS you are already writing; never page design |
| Auto-edit | Suggests follow-on changes from cursor movement and recent edits (starts after your first character edit) | Propagating a token or class rename; review every suggestion |
| Prompts | Saved, shareable prompt templates in the Prompt Library | The reusable design procedure (below) |
| Cody CLI | `cody` command (npm `@sourcegraph/cody`) | Scripted questions; check what your version still supports before automating |

Edit modes: full Quick Edit + Chat Panel Edit in VS Code and JetBrains;
Visual Studio inline editing is experimental and limited. Terminal access
for agentic context works in VS Code, JetBrains and Visual Studio
extensions, not on the web.

## Context: the actual product

- **Default context chips** — chat starts with the open file and repository
  pre-filled. An empty chip means Cody searches generally available context;
  check the chips before trusting an answer about "our button".
- **`@`-mentions** — files, symbols, directories, repositories and web URLs
  (full `https://` prefix). Mentioned files are prioritised while the
  repository is still searched. Local/current-repository mentions need the
  repository indexed; Enterprise admins add projects for indexing, and only
  supported code hosts can be indexed.
- **Agentic context fetching** — on by default (`cody.agenticContext`
  disables it). A mini-agent evaluates context and fetches more via search,
  MCP, OpenCtx and terminal before answering.
- **Context filters (Enterprise)** — admins set `cody.contextFilters` in
  site configuration with `include` / `exclude` repository patterns
  (Sourcegraph >= 5.4.0, VS Code >= 1.20.0, JetBrains >= 6.0.0, feature
  flag `cody-context-filters-enabled`). Only-`include` restricts Cody to
  matching repositories; only-`exclude` blocks matching ones — and with
  `exclude` rules defined, Prompts stop working in chat while plain chat
  still answers. Filters are a context control, **not a security boundary**
  for whatever tool replaces Cody.
- **`.cody/ignore` is sunset** — the experimental ignore file is no longer
  maintained; Sourcegraph points Enterprise users at context filters. Do
  not write new ignore files expecting protection.
- **Deep Search / MCP filters differ** — they use a separate experimental
  setting (`agents.contextFilters`, exclusion list only). Cody's filters do
  not carry over by themselves; re-express exclusions before connecting a
  new agent, and set that agent's own exclusions too.

Design rule: retrieved code is a lead, not proof. Cody can surface a
component from any connected repository — read it, check its tokens and
states, then extend the original instead of cloning it.

## Prompts instead of skills

Cody has no confirmed native Agent Skills discovery — no `.cody/skills`
folder that auto-loads `SKILL.md` by description. Its reusable-instruction
mechanism is the **Prompt Library**:

- Prompts are created, edited and shared in the Prompt Library (Tools >
  Prompt Library in the Sourcegraph instance, or from the extension).
- Core built-ins ship for everyone: `document-code`, `explain-code`,
  `find-code-smells`, `generate-unit-tests`.
- A prompt can embed dynamic context — current selection, current file,
  current repository, current directory, open tabs — plus specific
  `@`-mentions of symbols, directories, files, repositories and URLs
  (beta `@` menu in the library since Sourcegraph 6.0). Dynamic mentions
  resolve against the runner's workspace at run time.
- Visibility is Public or Private; draft prompts stay hidden until
  published. Prompt tags are Enterprise-only and admin-created.
- Running prompts needs the Cody extension signed in to the instance.

So this skill loads in Cody two ways: (1) save a Prompt Library prompt that
carries the procedure's spine — brief answers, register, token names,
section order, verification checklist — with dynamic mentions for the
current file/repository; (2) `@`-mention this `SKILL.md` (and
`references/design-system.md`) in chat when starting a page. The same folder
auto-loads natively in Claude Code, Cursor, Codex, Amp and other Agent
Skills tools, which is where it will live after 31 January.

**Export before the deadline.** No published export or migration plan for
saved prompts and context rules was found as of 24 December 2026. Copy every
team prompt and rule out by hand now — into `AGENTS.md` for always-on law
and skill folders for procedures — and review each one as you move it.

## MCP inside Cody vs the Sourcegraph MCP server

Two different things share the acronym; do not confuse them in a plan.

**MCP in Cody** (context for Cody): local servers only, Tools capability
only (no Resources/Prompts), invoked by agentic context fetching — not via
`@`-mentions. Disabled by default; an admin enables the
`agentic-context-mcp-enabled` feature flag on the Enterprise instance.
Configure per user in extension settings: `cody.mcpServers` in VS Code
`settings.json`, or `cody_settings.json` in JetBrains (absolute command
path required — `which npx`), or through the extension's MCP Settings UI
where individual tools can be disabled. There is no `~/.sourcegraph/cody/mcp.json`;
that path is a guess that circulates and is wrong. CLI/JetBrains settings
live in `~/.sourcegraph/cody_settings.json` in HOCON format, not JSON.
Design use: one browser server (navigate + screenshot) beats forty tools;
every server's tool definitions tax the context window.

**Sourcegraph MCP server** (context for other agents): exposes Code Search,
navigation (definitions, references via the code graph), commit history and
ownership to agents such as Claude Code, Codex, Cursor, Copilot, OpenCode
and Amp, with OAuth or access-token auth. Listed under the Enterprise plan
(single-tenant cloud or self-hosted; public pricing checked December 2026
starts at a $16,000 annual contract) — keeping Sourcegraph context after
Cody means staying a Sourcegraph customer. Deep Search is available on
Enterprise Starter and Enterprise but does not work for bring-your-own-key
customers.

## Models and BYOK

Enterprise admins configure models with `modelConfiguration`: Sourcegraph-
provided models through the Cody Gateway, or bring-your-own-key routing
directly to a provider (Anthropic, OpenAI and others), including partial
overrides per model namespace. At least one model must be available for each
Cody feature (chat, edit, autocomplete, tools) or that feature breaks.
Pick the strongest allowed model for register, hierarchy and copy; a fast
model for autocomplete and mechanical edits. Which provider sees client
code is an admin/BYOK decision settled before the first design chat, not a
prompt instruction. Note the migration trap: BYOK customers cannot use Deep
Search, so a BYOK-heavy Cody setup has the thinnest Sourcegraph-native
landing spot.

## Migration table — Cody job to next home

| Cody job | Realistic next home | Check first |
| --- | --- | --- |
| Chat about code across repos | Deep Search, or your new agent + Sourcegraph MCP server | Deep Search credits/plan; BYOK exclusion |
| Editor chat + edits | Claude Code, Cursor, Copilot, Codex, Amp (see matching skills) | Which agent the team standardises on |
| Autocomplete / auto-edit | Copilot, Cursor Tab, Zed Edit Prediction, Tabnine completions | Amp dropped completion Jan 2026 — not a refill |
| Saved prompts | `AGENTS.md` (always-on) + Agent Skills folders (procedures), moved by hand | No export found — copy before 31 Jan 2027 |
| Cross-repo context | Sourcegraph MCP server connected to the new agent | Enterprise plan required |
| Context filters | `agents.contextFilters` (exclusion-only) + the new tool's own exclusions | Filters are not a security boundary |
| Large multi-repo changes | Agentic Batch Changes | Separate product, priced on merged changesets |
| This design skill | Native skill folders in the replacement agent | Already standard `SKILL.md` — copy the folder |

## Older guides to distrust

Free/Pro pricing pages, "Cody for Web", Search Notebooks, `.cody/ignore`
tutorials, commands (replaced by Prompts), and any 2026 review calling Cody
a safe long-term Enterprise bet all predate the 9 November 2026 sunset.
Model lists in any guide are a dated snapshot; check the instance's
`modelConfiguration` and Sourcegraph's docs.
