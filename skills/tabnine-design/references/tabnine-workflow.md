# Tabnine workflow — verified 2026-12-25

Grounding for `tabnine-design`. Sources: Tabnine documentation
(docs.tabnine.com) as read in 2026 guides checked 2026-12-13 to
2026-12-22 — Agent, guidelines, Coaching Guidelines, Context Engine,
native tools, MCP governance, models, deployment, privacy, provenance,
supported IDEs, CLI and OpenCode plugin pages — plus the Tricentis
acquisition press release (2026-07-30) and archived pricing pages
captured September 2026. Model lists, prices and versions are dated
snapshots; re-check docs.tabnine.com before relying on them.

## Ownership and pricing status

- Tricentis announced its acquisition of Tabnine on 2026-07-30. The
  stated plan integrates Tabnine's Enterprise Context Engine into
  Tricentis's Agentic Quality Engineering Platform. The release does
  not state what happens to IDE assistant plans, prices or roadmap.
- `tabnine.com/pricing` redirects to a Tricentis contact form (from
  late September 2026; a normal pricing page was still archived on
  2026-09-18). No per-seat price is published today. Docs name
  Starter, Pro and Enterprise tiers; Enterprise (SaaS and private
  installation) is set up with the Tabnine team, not self-serve.
- Last public list prices (archived September 2026, annual terms,
  quote buttons, no monthly option shown): Code Assistant $39 per
  user per month (completions, chat, major IDEs, Jira, security
  controls, private deployment choices); Agentic Platform $59 per
  user per month (adds autonomous agents with optional oversight,
  Coaching Guidelines, CLI, MCP, Context Engine); Headless Agents
  $1,200/month Business and $5,000/month Enterprise; standalone
  Enterprise Context Engine by quote. Tabnine-provided model access
  added consumption at provider cost plus a handling fee (5% in one
  capture). Basic (free) and Dev tiers are retired. Treat these as
  the most recent list, not a quote — confirm in writing.

## Surfaces

- **Completions** — inline single-line, multi-line and full-function
  suggestions, with a pause control and acceptance logs.
- **Chat** — in-IDE questions over open files, selection, connected
  repository context and Jira issues; explain, generate tests,
  refactor.
- **Agent** — autonomous, task-oriented, acts inside the developer's
  environment: codebase-wide refactoring, test generation,
  documentation, policy validation. It decides when to check in for
  input or approval, e.g. before a complex workflow — a conservative
  loop that trades autonomy for fewer surprises.
- **Terminal** — see the CLI section below; the legacy CLI is ending
  and the replacement is a managed OpenCode distribution.
- **Headless agents** — CI/CD workflows (code generation, review,
  test, remediation) as a separately priced add-on. Licence note from
  the CI docs: one user per seat; pipeline use means contacting the
  vendor.

Supported editors (docs table, December 2026): VS Code 1.93.1+,
JetBrains IDEs 2023.3+ (IntelliJ IDEA, PyCharm, WebStorm, PhpStorm,
Android Studio, GoLand, CLion, Rider, DataGrip, RustRover, RubyMine,
DataSpell, Aqua), Eclipse 4.28+, Visual Studio 2022 and 2026 on
Windows. Other editors get legacy plugins without advanced
completions and Chat, or unofficial community plugins — Neovim and
Zed are outside the supported set.

## Guidelines — the always-on instruction layer

- Markdown files in `<project>/.tabnine/guidelines/` or
  `~/.tabnine/guidelines/` (personal). Injected automatically at the
  start of every Agent session as custom system prompts: workflow
  rules, tool instructions, team standards.
- Docs describe them as an analog of `agents.md` — similar idea, not
  compatible. The IDE Agent does not read `AGENTS.md` or `CLAUDE.md`;
  an unreferenced root file has zero effect. Mirror relevant
  sections into a guideline file and keep the sync manual and noted.
- Recommended shape: one file per concern (`coding-standards.md`,
  `error-handling.md`, `testing.md`, `design.md`), hierarchical,
  each around 500 lines or less — every session pays the token cost.
  Typical structure: title, overview, instructions with subsections,
  examples.
- **Admin Console precedence:** organisation guidelines set centrally
  override personal guideline files automatically, org-wide, in IDE
  chat and CLI sessions alike. Changes propagate within about 15
  minutes, or immediately on IDE/extension restart. Behaviour can
  change with no repo diff — check the console first when debugging.
- **Coaching Guidelines** encode organisational review standards —
  what reviewers flag — and were an Agentic Platform feature on the
  last public price list. Design review rules (contrast, token use,
  breakpoint direction) belong here or in a design guideline.

## Skills

- A skill is a folder containing `SKILL.md` with `name` and
  `description` frontmatter, in `<project>/.tabnine/skills/` or
  `~/.tabnine/skills/`. Skills load only when relevant to the task —
  task-triggered procedures, distinct from always-loaded guidelines.
- No centralised org override for skills is documented; skills
  configuration is project- or user-level. Governance reaches skills
  indirectly through tool, MCP and model policy.
- This skill installs at `.tabnine/skills/tabnine-design/` (project)
  or `~/.tabnine/skills/tabnine-design/` (personal).

## MCP

- IDE config: `.tabnine/mcp_servers.json` in the project root, or
  `~/.tabnine/mcp_servers.json`. Each server: `command`, optional
  `args` and `env`. A project folder must be open or the MCP engine
  stays dormant. The docs' Jira example runs the Atlassian server
  through Docker.
- Administrators govern which MCP servers are allowed (MCP
  governance / allow-list). Every server adds tool definitions to
  context — keep the set small.
- The OpenCode-based terminal ships two built-in MCP servers:
  `tabnine-context` (remote codebase search) and `tabnine-coaching`
  (organisation coding guidelines).

## Context Engine and personalisation

Three layers in the docs: local code awareness (open file, related
files, types in scope, retrieval-augmented generation — called the
most effective component for Pro and Enterprise), global code
awareness over connected repositories the developer does not have
open (labelled Private Preview), and model customisation
(Enterprise only; private fine-tuned models trained on your code,
accessible only to your team, stored on your private setup).
Connections cover GitHub, GitLab, Bitbucket and Perforce, with Jira
Cloud/Data Center as chat context. The Enterprise Context Engine is
described as a hybrid graph-and-vector model of repositories,
documentation, tickets and APIs tracing dependencies and blast
radius — the asset Tricentis bought. The retrieval index is computed
on the server GPU; code is not stored, shared or trained on under
the stated policy. Local workspace indexing and admin control changed
in 6.3.0, so older setup guides may be stale.

## Deployment and privacy

Four deployment options: secure SaaS (Starter, Pro, Enterprise;
end-to-end encryption; SOC 2 and GDPR claimed, trust centre for
detail); VPC on GCP/AWS/Azure (Enterprise, Kubernetes cluster in
your cloud, no Tabnine access, controlled updates); on-premises
(Enterprise, same cluster on your servers); fully air-gapped
(Enterprise; metrics to your Prometheus, logs to your aggregator,
attribution database installable on-premises). Private installation
means operating a Kubernetes cluster with GPU capacity.

Privacy: "no-train-no-retain" with ephemeral processing — request
context (chat history, code lines, types, imports, related files,
errors) is deleted after the answer. Tabnine Protected models are
trained only on permissively licensed open source. Qualifications:
third-party chat models may carry different privacy terms (the admin
model allow-list is therefore a privacy control; private
installations can use private endpoints and connect/fine-tune their
own models), and telemetry is sent (plugin config, machine details,
hashed email/hostname/IP, IDE type/version, aggregated suggestion
counts; docs say no code or personal data in cluster metrics).

## Models

Admins specify which models the organisation may use. The December
2026 docs list included Claude (4.8/4.7/4.6/4.5 Opus, 4.6/4.5/4
Sonnet, 4.5 Haiku), GPT (5.5, 5.4, 5.3/5.2 Codex, 5.2, 5, 4o),
Gemini (3.5/3.1/3.0 Pro) and open-weight models (Devstral, MiniMax,
GLM, Qwen Coder), marking thinking models and CLI availability, with
a warning that the list changes frequently. Self-managed endpoints
(Amazon Bedrock, Azure AI Foundry, Google agent platform,
OpenAI-compatible APIs) and a monthly Agent budget are documented.
Usage analytics and quota/license limits sit in the Admin Console.

## Provenance and attribution

Two layers: training-time (Protected 2 trained exclusively on code
without use restrictions) and inference-time (generated chat code
checked against publicly visible GitHub, matches flagged with source
repository and licence). The check calls `attribution.tabnine.com`
(older `api.tabnine.com/attribution` still supported), runs last in
generation, and cannot be overridden by custom behaviours or
commands; air-gapped deployments can install the attribution
database on-premises. Censorship/`check_provenance` settings can
force rewrites of non-permissive matches. It is a licence-risk
filter over chat output, not a guarantee for every agent-written
line — keep normal licence scanning.

## The CLI is ending; OpenCode replaces it

- Legacy Tabnine CLI: maintenance mode since 6.6, critical updates
  only through 2026-12-31, then fully deprecated. Its documented
  feature set included Plan Mode (read-only research until a written
  plan is approved), checkpointing, hooks, `SKILL.md` skills,
  sub-agents, OS-level sandboxing (macOS Seatbelt; Docker/Podman
  containers on Linux; network proxy mode), a YOLO mode approving
  every tool call with an admin toggle to block it org-wide (off by
  default), and GitHub Actions/Bitbucket/GitLab CI integrations. A
  migration page exists for CLI users.
- Replacement: the Tabnine plugin for OpenCode — "Tabnine's
  distribution of the OpenCode CLI coding agent". Installs a managed
  OpenCode plus plugin under `~/.tabnine/opencode`, launched with
  `tabnine`; the old CLI is renamed `tabnine-legacy`. Sign-in by
  browser or personal access token from the Admin Console;
  `TABNINE_TOKEN` is the recommended route for scripts and CI.
- Provider locked to `tabnine` — no other providers appear. Built-in
  MCP: `tabnine-context` and `tabnine-coaching`. Organisation
  governance (guidelines, tool prompt/block rules, MCP governance,
  model availability, quota and licence limits) is set in the Admin
  Console, applied automatically, and local overrides are blocked.
- "Everything else you see in a session is standard OpenCode": your
  own OpenCode install stays untouched and existing OpenCode
  configuration (settings, MCP servers) carries over — including
  OpenCode's instruction-file handling, which is a different surface
  from the IDE Agent's guidelines-only rule. See `opencode-design`
  for the underlying agent.

## Governance summary (Admin Console)

Model availability and quota, tool rules (allow / ask before /
block), MCP allow-list, org guidelines overriding personal ones,
Coaching Guidelines, usage analytics, licence limits, SCIM 2.0
user/group sync, SOC 2 / ISO 27001 / GDPR in the Trust Center. For
design work the practical reading: settle model, tool and MCP
policy with the admin before the build, and expect behaviour changes
to arrive from the console, not the repo.

## Migration table — older guides vs current

| Older guide says | Current (Dec 2026) |
| --- | --- |
| Free Basic tier, Dev/Pro self-serve pricing | Retired; no published price, sales-led since Tricentis acquisition |
| Autocomplete plugin is the product | Completions + Chat + autonomous Agent + Context Engine |
| Tabnine CLI is the terminal future | Legacy CLI deprecated after 2026-12-31; OpenCode distribution replaces it |
| Put rules in `AGENTS.md` | IDE Agent ignores it; use `.tabnine/guidelines/` (admin may override) |
| Pick any model with your own key | Admin allow-list; terminal provider locked to Tabnine |
| SaaS only | SaaS, VPC, on-premises, fully air-gapped (Enterprise) |
| Provenance is a marketing claim | Documented attribution check with endpoint/on-prem database |
