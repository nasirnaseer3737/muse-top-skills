# VS Code Workflow

How to work in Visual Studio Code so the site stays buildable and
publishable: real HTML/CSS/JS files in a project folder, GitHub
Copilot in Ask/Edit/Agent mode, Agent Skills in `.github/skills`,
custom instructions and reusable prompts, model and harness choice,
Live Preview in the editor, workspace settings and tasks, and Git
branching. Grounded in code.visualstudio.com as read live on
2026-12-08, the official VS Code Agent Skills reference, and the VS
Code 1.109 release notes, verified 2026-12-08.

## What code.visualstudio.com itself teaches

The VS Code homepage (read live 2026-12-08) is a product-design
lesson in itself:

- **One clear promise, repeated:** "Code with precision, collaborate
  with or orchestrate a team of agents, and continue your work
  wherever you are." The headline states the whole product in one
  line; everything below it proves that line.
- **One idea per section:** "Code with precision" (write, debug,
  test, refactor without breaking flow), "Collaborate with agents"
  (agents that understand the codebase, work through a plan, review
  results without leaving the editor), "Orchestrate a team of
  agents" (teams of agents in parallel, across repositories, tracked
  in one place), "Continue working across every surface" (start in
  VS Code, answer from GitHub Mobile, course-correct in Copilot CLI,
  review the pull request on GitHub.com) — short headlines, one
  supporting line each, no section trying to say two things.
- **Show the tool doing the work:** the hero is the product itself
  — the editor, the agent, the code. VS Code does not describe the
  product with stock photos — it shows the product working.
- **Make it your own:** "Any language" (JavaScript, TypeScript,
  HTML and CSS out of the box), "Any extension" (thousands in the
  Marketplace), "Any environment" (Windows, macOS, Linux,
  vscode.dev, containers, SSH, WSL, Dev Tunnels, GitHub
  Environments) — three short blocks, each one promise, each one
  proof.
- **Open source, in the open:** 3,000+ contributors, 56,000+ PRs
  merged, the roadmap and iteration plans public. The page ends
  with real recent merges, not a marketing claim.

Borrow the mechanism (one promise, one idea per section, show the
work, three short proof blocks), never the look.

## VS Code in 2026 — the AI code editor

VS Code's homepage now calls itself "a free, open source AI code
editor for agent-first development", and the 2026 product work backs
that up:

- **Agent Skills are generally available:** VS Code 1.109 (the
  January 2026 release, out 4 February 2026) made Agent Skills
  generally available and enabled by default
  (`chat.useAgentSkills`). Version 1.108 (December 2025) had them
  as an experimental feature. A skill is a folder of instructions,
  scripts and resources Copilot loads when the task matches.
- **Multi-agent, by design:** 1.107 (December 2025) introduced
  multi-agent orchestration, and 1.109 pitches VS Code as "the home
  for multi-agent development" — agent sessions, custom agents,
  MCP Apps in chat.
- **Choose your model and harness:** Anthropic, OpenAI, Google,
  Microsoft and open-weight models, or BYOK from any provider; the
  harness can be Copilot, Claude or Codex. Pick per task, not once.
- **Continue across every surface:** a task started in VS Code can
  be answered from GitHub Mobile, course-corrected in Copilot CLI,
  and reviewed as a pull request on GitHub.com.

The 2026 workflow, in order: define the project system (goals,
audience, conversion events, sitemap, content model, design tokens)
→ one bounded agent or manual pass (one page or section, clear
constraints) → refine in the editor by hand → branch important
changes → run production QA (mobile and desktop layouts, keyboard
access, contrast, motion, forms, links, metadata, redirects,
performance) → serve locally, check it live, then ship and monitor.

## Agent Skills — where they live and how they load

The official Agent Skills reference (code.visualstudio.com, read
2026-12-08) is the authority. The rules that trip people up:

| Harness | Project skills | Personal skills |
| --- | --- | --- |
| Copilot | `.github/skills/` | `~/.copilot/skills/` |
| Anthropic Claude | `.claude/skills/` | `~/.claude/skills/` |
| OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` |
| Local (deprecated) | `.github/skills/` | `~/.copilot/skills/` |

- **Project skills are shared through Git.** A skill committed to
  `.github/skills/` works for everyone who opens the repository —
  that is the whole point of putting a design skill in the repo.
  Personal skills live in the home directory and follow the user
  across workspaces.
- **`name` must match the folder, exactly.** Only lowercase
  letters, numbers and hyphens, maximum 64 characters, no slashes,
  colons, dots or namespace prefixes. A skill whose name does not
  match its directory **silently fails to load** — no error, it
  just never appears.
- **`description` is the trigger.** It must say what the skill does
  AND when to use it, maximum 1024 characters. Copilot decides to
  load the skill from this field, so a vague description means a
  skill that never fires.
- **Optional frontmatter fields:** `argument-hint` (hint text in
  the chat input when the skill is invoked as a slash command),
  `user-invocable` (defaults to `true`; `false` hides the skill
  from the `/` menu while the agent can still load it
  automatically), `disable-model-invocation` (defaults to `false`;
  `true` means manual `/` invocation only), `context` (defaults to
  inline — instructions join the parent agent's context; `fork`
  runs the skill in a dedicated subagent and returns only the final
  result, which needs the `github.copilot.chat.skillTool.enabled`
  setting).
- **Progressive loading:** the agent reads the frontmatter first,
  then the body, then the referenced files and scripts only when
  they are needed. Keep the body tight and point at
  `references/` for the heavy detail.
- **The standard is portable:** skills written for VS Code work in
  GitHub Copilot in VS Code, Copilot CLI, the Copilot cloud agent,
  Copilot code review and the Copilot app — and in Claude Code,
  Cursor, AntiGravity and Codex, which read the same
  `SKILL.md` format from their own skill directories. Learn more at
  agentskills.io.
- **Extensions can contribute skills** through the `chatSkills`
  contribution point in `package.json`, pointing at a directory
  that contains a `SKILL.md`.

## Copilot modes — Ask, Edit, Agent

Open the Copilot Chat panel (`Ctrl+Alt+I` on Windows/Linux,
`Cmd+Alt+I` on macOS). The mode selector sits at the top of the
chat input. There are three modes:

| Mode | What it does | Use for |
| --- | --- | --- |
| Ask | Conversational answers, no changes | Questions about code or concepts, exploring ideas |
| Edit | Suggests edits across the files you specify; you review and accept or discard inline | A named change in known files |
| Agent | Plans, reads and edits multiple files, runs terminal commands, searches the codebase, installs packages, iterates until the task is complete | A build — one page or section at a time |

Agent mode shipped to all users in April 2025, with MCP support
rolling out at the same time. By January 2026 VS Code formalised
itself as a full AI agent platform: custom agent creation, deeper
tool orchestration, richer workspace context controls.

- **Use Agent for a build, Ask for a question, Edit for a named
  change.** Scoping a prompt to a single file in Agent mode wastes
  the mode — give it the task and let it find the files.
- **Watch the tool calls:** each step shows as a collapsible tool
  call in the chat panel, so you can see which files it read and
  changed. Review every diff before accepting it.
- **The tools icon** next to the mode selector toggles individual
  agent tools on and off.
- **Model picker:** the model behind the agent is a per-task
  choice in the chat panel — the lineup changes often, so check
  the live picker rather than memorising a list.

## Custom instructions, prompts and chat modes

Copilot reads several layers of instructions automatically, with no
flag required. Most of the value sits in the two layers people skip:

- **Repo-wide:** `.github/copilot-instructions.md` — plain
  Markdown, injected into every Copilot request against that
  repository. Encode the project's conventions here: stack, naming,
  test rules, the design tokens. This is where the design system
  lives so every agent session starts from the same rules.
- **Path-specific:** `.github/instructions/*.instructions.md` —
  each with YAML frontmatter declaring an `applyTo` glob (for
  example `applyTo: "src/components/**/*.css"`), so the CSS rules
  and the JavaScript rules can genuinely differ instead of one
  file trying to hold both.
- **Agent-specific:** `AGENTS.md` at the repository root (or at
  deeper levels — the nearest one to the file being edited wins).
  Read by agent mode and the cloud agent specifically, not by plain
  chat. If the team also uses other AI coding tools, `AGENTS.md`
  is the strongest single investment: one instruction file, many
  tools.
- **User-level:** a personal instructions file in the profile
  directory, layered on top of whatever the repo defines.
- **Reusable prompt files:** `.prompt.md` files hold a prompt the
  team runs again and again — a design review, a contrast audit,
  a section build — invoked from chat instead of retyped.
- **Custom chat modes:** `.chatmode.md` files define a mode with
  its own prompt persona, tool set and model — for example a
  "design review" mode that can read and comment but never edit.

These instructions do not show up in the chat transcript. To
confirm they are actually being applied, check the References list
under a Copilot response — the instructions file should be listed
there.

## MCP — giving the agent real-world tools

Model Context Protocol servers connect agent mode to external tools
and data sources. MCP servers are configured in
`.vscode/mcp.json`. Copilot supports MCP servers directly in agent
mode, the Copilot CLI and the cloud agent. An MCP server is how the
agent reaches a design tool, a CMS or a deployment target it could
not otherwise touch — configure the server once, in the workspace,
and every agent session can use it.

## The editor — code-first design

VS Code is a code editor first, and that is its strength for design
work: the design is the code, so there is no export step, no
translation loss, no locked canvas.

- **Real files, real structure:** HTML, CSS and JavaScript live in
  the project folder with the rest of the site. Semantic HTML is
  the SEO and accessibility structure — one H1, real `<header>`,
  `<nav>`, `<section>` and `<footer>` tags, not divs for
  everything.
- **Emmet is built in:** type `section.hero>h1+p+button` and expand
  it into the full structure. It is the fastest way to lay out a
  section by hand.
- **Split editor and side-by-side diff:** keep the HTML and the
  CSS open together, or the design tokens beside the component
  that uses them. Review agent changes as a diff, not as a
  summary.
- **Integrated terminal:** run the dev server, the build, the
  contrast script and the tests without leaving the editor.
  Agent mode runs terminal commands itself and reads the output.
- **Workspace settings:** `.vscode/settings.json` holds the
  project settings (formatter, tab size, file associations);
  `.vscode/tasks.json` holds the build and serve tasks;
  `.vscode/launch.json` holds the debug configuration. Commit
  them — they are part of the project, and every contributor gets
  the same setup.
- **Multi-root workspaces:** open several folders in one window
  when the design system and the site live in different repos.
- **Git, built in:** branch before a risky change, review diffs,
  commit one section at a time. A design change is a commit, and
  the site keeps its history.
- **Themes and Settings Sync:** pick a theme that keeps the code
  readable for long sessions, and sync settings, keybindings and
  extensions across machines.
- **Extensions that matter for design work:** Live Preview (serve
  the page beside the code and watch it update as you type),
  Prettier (one formatter, no arguments), Stylelint and ESLint
  (catch the typos the eye misses), and a colour-preview extension
  that shows the actual colour next to every hex value.

## Preview — in the editor, verify in the browser

- **Live Preview:** Microsoft's Live Preview extension serves the
  project and shows the page in an editor tab beside the code,
  updating as you type. It is the fastest loop for layout work —
  change a value, see the page move.
- **Simple Browser:** a lightweight browser inside VS Code for a
  quick look without leaving the editor.
- **The real check is still a real browser:** open the page at
  390px, 768px and 1440px in Chrome or Firefox, on a real phone
  and a real desktop. The editor preview is for speed; the browser
  is for truth. No horizontal scroll at any width, tap targets at
  least 44×44px, hero headline fitting without clipping.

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

## From Figma, Framer or Webflow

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

## Sources

- code.visualstudio.com homepage, read live 2026-12-08 — "Code
  with precision, collaborate with or orchestrate a team of
  agents, and continue your work wherever you are", Code /
  Collaborate / Orchestrate / Continue, model and harness choice
  (Anthropic, OpenAI, Google, Microsoft, open-weight, BYOK;
  Copilot, Claude, Codex), any language / any extension / any
  environment, open source (3,000+ contributors, 56,000+ PRs
  merged).
- VS Code Agent Skills reference
  (code.visualstudio.com/docs/agents/reference/agent-skills-reference),
  read live 2026-12-08 — skill locations per harness
  (`.github/skills`, `.claude/skills`, `.agents/skills`,
  `~/.copilot/skills`, `~/.claude/skills`, `~/.agents/skills`),
  SKILL.md frontmatter rules (name lowercase/hyphens only, max
  64 chars, must match directory, invalid names silently fail;
  description what + when, max 1024 chars; argument-hint,
  user-invocable, disable-model-invocation, context: fork),
  forked subagent execution
  (`github.copilot.chat.skillTool.enabled`), extension
  `chatSkills` contribution, Agent Skills standard at
  agentskills.io.
- VS Code 1.108 (December 2025) and 1.109 (January 2026, released
  4 February 2026) release notes — Agent Skills experimental in
  1.108, generally available and on by default in 1.109
  (`chat.useAgentSkills`); 1.107 multi-agent orchestration; VS
  Code as the home for multi-agent development.
- GitHub Copilot in VS Code guides, verified 2026-12-08 — Ask /
  Edit / Agent modes (`Ctrl+Alt+I`), agent mode generally
  available April 2025, custom instructions
  (`.github/copilot-instructions.md`,
  `.github/instructions/*.instructions.md` with `applyTo`),
  reusable `.prompt.md` files, custom `.chatmode.md` modes,
  `AGENTS.md`, MCP servers in `.vscode/mcp.json`, model picker.
