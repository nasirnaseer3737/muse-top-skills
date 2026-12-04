# Cursor workflow — rules, skills, Agent mode

Verified 2026-12-04 against Cursor's own docs (cursor.com/docs/skills,
cursor.com/docs/rules) and independent guides, plus a live read of
cursor.com's homepage. Use this file when the design task needs Cursor
mechanics — writing rules, invoking the skill, or steering Agent.

## Project rules — `.cursor/rules/*.mdc`

A project rule is a Markdown file with YAML frontmatter on top and the
instructions underneath. The three frontmatter fields decide when the rule
enters the agent's context:

| Rule type | Frontmatter | When it applies |
| --- | --- | --- |
| Always Apply | `alwaysApply: true` | Every chat session; globs and description are ignored |
| Apply to Specific Files | `alwaysApply: false`, `globs` set | When a file matching the pattern is in context |
| Apply Intelligently | `alwaysApply: false`, `description` set, no globs | Agent reads the description and pulls the rule in when relevant |
| Apply Manually | `alwaysApply: false`, no description, no globs | Only when @-mentioned in chat, e.g. `@design-system` |

Example — the design tokens every session must follow:

```md
---
description: Design tokens for this site — register, type scale, palette, spacing. Use when designing or styling any page.
globs: "*.css,*.scss,*.html"
alwaysApply: false
---

- Register: Editorial. Display face: Sora. Body face: Inter.
- Palette: #fafafa background, #111111 text, #2563eb accent (CTA only).
- Spacing unit: 8px. Section padding 80-120px desktop, 48-64px mobile.
- One primary action per page: book a call.
```

Rules that matter:

- Keep always-apply rules short — they cost context in every chat.
  Detail lives in the skill and its references, not in the rule.
- Pick the narrowest activation type that works. A glob-scoped rule
  (`globs: "*.css,*.scss"`) is better than always-apply for style-only
  conventions.
- The old single `.cursorrules` file in the project root is legacy and
  slated for deprecation — migrate it to `.cursor/rules/*.mdc`.
- Rules do **not** affect Cursor Tab (autocomplete) or other AI features
  — only Agent/chat sessions.
- Other rule sources: User Rules (global, in Cursor Settings), Team Rules
  (Team/Enterprise plans, set in the dashboard), and `AGENTS.md` in the
  project root, which applies to every conversation.

## Skills — where Cursor looks

| Location | Scope |
| --- | --- |
| `.agents/skills/` | Project-level (vendor-neutral; Codex reads it too) |
| `.cursor/skills/` | Project-level |
| `~/.agents/skills/` | User-level, all projects on this machine |
| `~/.cursor/skills/` | User-level, all projects on this machine |

Cursor also reads `.claude/skills/` and `.codex/skills/` for compatibility,
and a `.cursor/skills/` folder inside a nested project directory is scoped
to files under that directory (useful in monorepos). A skill is a folder
containing `SKILL.md` (frontmatter `name` + `description`, then Markdown
instructions), plus optional `scripts/`, `references/` and `assets/`.
Cursor discovers skills at startup; the agent loads one when a request
matches its description, or the user invokes it by typing `/` in Agent
chat and picking its name. Built-in skills include `/create-skill`,
`/review`, `/review-security` and `/migrate-to-skills` (converts existing
rules and slash commands into skills).

Two extra frontmatter fields worth knowing:

- `paths` — glob patterns; the skill only surfaces when matching files
  are involved.
- `disable-model-invocation: true` — the skill never runs on its own;
  it behaves like a slash command and runs only when typed as
  `/skill-name`. Use it for anything destructive (deploys, deletes).

## Agent mode and the autonomy slider

Cursor's own homepage states the idea plainly: "you control how much
independence to give the AI. In Cursor, you can do Cmd+K for targeted
edits, or let it rip with the full autonomy agentic version." (Andrej
Karpathy, quoted on cursor.com.) Apply it to design work:

- **Cmd+K (inline edit)** — one headline, one colour, one spacing fix.
  Select the code, describe the change, accept or reject.
- **Agent mode (formerly Composer)** — a whole section or page, in real
  files, with checkpoints. Give it one section per turn; a whole-page
  prompt in one turn drifts.
- **Checkpoints** — Agent keeps checkpoints of its edits. Before a risky
  redesign, note the checkpoint so a direction that fails can be rolled
  back instead of patched over.
- **@-mentions** — `@Files` for the page, `@Docs` for a framework's docs,
  `@Codebase` when the agent needs the existing tokens. Mention the
  design-system rule by name when prompting.
- **Model choice** — a frontier model for design judgment (register,
  hierarchy, copy); a faster model for mechanical edits once the design
  is settled. Cursor lets the user choose between models from OpenAI,
  Anthropic, Gemini, SpaceXAI and Cursor.
- **Parallel agents** — Cursor can run agents in parallel (including in
  the terminal, Slack and GitHub PR review). For design, keep one agent
  on the page at a time; parallel agents are for parallel features, not
  parallel opinions on the same hero.

## What cursor.com itself teaches (live read, 2026-12-04)

Cursor's homepage is a developer-tool site that follows the same rules
this skill teaches, which makes it a useful reference for that niche:

- **Dark palette, one accent.** Near-black background, white text, a
  single accent carrying every CTA — the 60/30/10 rule with the accent
  reserved for the action.
- **Short benefit sections, not feature dumps.** Headlines like "Works
  autonomously, runs in parallel" and "In every tool, at every step" —
  one promise per section, 8 words or fewer.
- **Named social proof.** Testimonials carry a face, a name and a
  company (Diana Hu, Y Combinator; Jensen Huang, NVIDIA; Andrej
  Karpathy, Eureka Labs) — anonymous quotes would be decoration.
- **The install command is the CTA.** `curl -fsSL ... | bash` sits on
  the page as the primary action, not buried in docs — the one action
  is visible without scrolling.
- **Model choice as a selling point.** "Use the best model for every
  task" — for a tool whose users care about models, the choice itself
  is the feature.
