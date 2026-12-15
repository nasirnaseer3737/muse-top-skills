# Aider workflow — the mechanics behind aider-design

Verified 2026-12-15 against aider.chat (homepage and docs: in-chat
commands, conventions, watch-files, linting and testing, images and web
pages, options reference, YAML config) plus harness surveys of skills,
`AGENTS.md` and MCP support across coding agents. Aider moves slower
than the IDE agents, but check `aider --version` and the docs before
copying a flag from a blog post.

## What Aider is

- Open-source (Apache-2.0) AI pair programming in the terminal, by
  Aider-AI. It edits code in your local git repo and commits every
  change with a sensible message.
- Model-agnostic: connects to almost any LLM, including local models.
  The homepage names Claude Sonnet, DeepSeek, and OpenAI o-series /
  GPT models as working best, but no vendor is required.
- Works across popular languages — Python, JavaScript, Rust, Ruby, Go,
  C++, PHP, HTML, CSS and dozens more — which is why it fits design
  work in real HTML/CSS/JS projects.
- Surfaces: the terminal chat (primary), a browser GUI (`--browser` /
  `--gui`), IDE watch mode (`--watch-files`), voice input (`/voice`),
  and a copy/paste mode for LLM web chat UIs. The browser GUI is a chat
  surface, not a preview of the page you are designing.

## The honest gap: no skills, no AGENTS.md, no MCP

This is the fact that shapes the whole skill:

- **No Agent Skills.** Aider does not implement the `SKILL.md`
  standard and scans no skills folder. Nothing is discovered by
  description; nothing loads on demand.
- **No automatic instruction file.** Aider does not auto-read
  `AGENTS.md` (or any equivalent) at startup. Instructions enter the
  chat only when you load a file explicitly.
- **No MCP client** in the documented feature set. External context
  comes from `/web` (scrape a page to markdown), `/run` (shell output
  shared with the chat), images, and files you add.

The bridge is the conventions mechanism: a Markdown file loaded
read-only into every session. That is how this skill is used in Aider:

```bash
# One session
aider --read path/to/aider-design/SKILL.md --read CONVENTIONS.md index.html styles.css

# Or inside the chat
/read-only path/to/aider-design/SKILL.md
```

```yaml
# .aider.conf.yml at the repo root — every session
read:
  - CONVENTIONS.md
  - path/to/aider-design/SKILL.md
```

Read-only files are sent in full and never edited. `/ls` lists what is
in the chat and in which role; if the rules seem ignored, check `/ls`
first — the usual cause is the file was never loaded.

The same `aider-design/` folder installs natively in agents that do
read the standard (`.claude/skills/`, `.cursor/skills/`,
`.agents/skills/`, `.opencode/skills/` and so on). Keep one copy of
the procedure; only the loading mechanism differs.

## CONVENTIONS.md — the brief file

- Plain Markdown, loaded with `--read CONVENTIONS.md`, `/read-only`,
  or `read:` in `.aider.conf.yml`. There is no magic filename Aider
  finds by itself; `CONVENTIONS.md` is the documented convention, not
  an auto-discovered file.
- Contents for design work: one action, audience, register, design
  tokens (colours, type scale, spacing base), never-dos, and the
  install / dev / test / build commands.
- Keep it short. Read-only files ride along on every message, so a
  bloated brief taxes every turn. Procedure lives in this skill;
  project facts live in `CONVENTIONS.md`.
- Split by job, not by habit: brief and tokens in `CONVENTIONS.md`,
  step-by-step design procedure in `SKILL.md`, both read-only.

## Configuration: .aider.conf.yml and .env

- Most options can be set in `.aider.conf.yml`. Aider loads it from
  the home directory, then the git repo root, then the current
  directory; the file loaded last wins. `--config <file>` loads only
  that one file.
- Design-relevant settings worth persisting:

  ```yaml
  model: sonnet
  read:
    - CONVENTIONS.md
    - path/to/aider-design/SKILL.md
  auto-commits: true
  lint-cmd: "css: <your-css-linter>"
  test-cmd: <your-test-command>
  auto-test: true
  map-tokens: 1024
  ```

- Lists can be a bulleted list or a single value (`read: CONVENTIONS.md`).
- API keys and secrets belong in a `.env` file or environment
  variables (`AIDER_...` equivalents exist for most options), never
  committed to the repo config. `.aider.conf.yml` is committable by
  design; treat it as public.

## Chat modes: code, ask, architect, help

Four modes divide talking about code from changing it:

| Mode | What it does | Design use |
| --- | --- | --- |
| `code` (default) | Edits files | Building a section, spacing and token passes |
| `ask` | Discusses, never edits | Agreeing the section plan, finding where tokens live |
| `architect` | Strong model plans in prose, editor model applies edits | Register, hierarchy and layout decisions |
| `help` | Answers questions about Aider itself | Flag and command lookups |

- `/ask <msg>`, `/code <msg>`, `/architect <msg>` apply to one
  message. `/chat-mode ask` switches persistently. Launch flags:
  `--chat-mode <mode>` or the `--architect` shortcut. The prompt shows
  the active mode (`>`, `ask>`, `architect>`).
- Architect mode is two model calls per turn — slower and dearer.
  `--editor-model` picks the editor; without it, a sensible default
  editor is chosen for the main model. `--weak-model` handles commit
  messages and chat summarisation.
- Switch models mid-session with `/model <name>`; spend the frontier
  model on decisions, a cheaper or local one on mechanical edits.

## File scoping and the repo map

Aider keeps two kinds of context separate:

- **Repo map (awareness).** A compact, ranked map of the whole
  codebase — important classes, functions, signatures and files —
  built with tree-sitter parsing and graph ranking, sized to a token
  budget (`--map-tokens`, `/map` to inspect what was sent). It lets
  the model reason about files it has not been shown in full. It does
  not make anything editable.
- **Chat files (permission).** Only files in the chat change:
  - `/add <file>` — editable, sent in full.
  - `/read-only <file>` — reference only, sent in full, never edited.
  - `/drop <file>` — remove from the chat, freeing context.
  - `/ls` — list known files and which are in the chat.
  - `/tokens` — token usage of the current chat context.

Design discipline: `/add` the template and stylesheet this step
changes, `/read-only` the token file and a component to match, `/drop`
both when the step ends. Adding the whole repo "to be safe" makes
edits less precise and every message dearer. Files can also be named
on the launch command line: `aider index.html styles.css`.

## Git: auto-commits, /diff, /undo

- Aider works best inside a git repository and commits whenever it
  edits a file, with a descriptive message written by the weak model.
- `/diff` — changes since your last message.
- `/undo` — revert the last commit, if Aider made it.
- `/commit` — commit edits you made outside the chat.
- `/git <args>` — run raw git without sharing output with the model.
- Start from a clean tree. Uncommitted human work in the same files
  tangles with auto-commits and makes `/undo` ambiguous. One section
  per turn keeps each commit small, reviewable and revertible.
- `--no-auto-commits` exists for workflows that commit by hand; only
  use it if you really commit just as often, or the safety net is gone.

## Edit formats

The model must express changes in a format Aider can parse reliably.
Aider picks per model; you can override with `--edit-format`:

| Format | How changes are expressed | Notes |
| --- | --- | --- |
| `diff` | SEARCH/REPLACE blocks quoting the original lines | Default for capable models; compact; fails if quoted text does not match exactly |
| `diff-fenced` | Fenced variant of the same | For models that need the fence |
| `whole` | Complete updated file | Simple and robust for weak models; expensive on large files |
| `udiff` | Unified diff, like git output | Token-efficient; demands format discipline |
| `editor-*` variants | The editor half of architect mode | Chosen for the editor model |

If edits repeatedly fail to apply, check the edit format before
rewriting the prompt. Large stylesheets want `diff`; tiny files
forgive `whole`.

## Linting and testing loops

- Built-in linters for most popular languages run automatically after
  changes (`--auto-lint`, default on). Custom linters:
  `--lint-cmd "python: flake8 --select=..."` — repeatable per
  language; the command receives filenames, prints errors, and exits
  non-zero on failure. A formatter wrapped in a shell script can serve
  as the linter, keeping generated CSS in house style.
- `/lint` lints in-chat files (or all dirty files) on demand;
  `aider --lint` lints and fixes, then exits.
- `/test <cmd>` runs a command and, on non-zero exit, adds the output
  to the chat so Aider can try to fix it. `--test-cmd <cmd>` plus
  `--auto-test` runs the suite after every edit; `aider --test` runs,
  fixes and exits.
- `/run <cmd>` runs any shell command and optionally shares the
  output — the way to feed the contrast script, a build log or a
  screenshot tool's result into the chat.
- For design work the minimum loop is the contrast check
  (`scripts/check-contrast.py`) plus a real browser look at 390px,
  768px and 1440px. Lint passing is not design verification.

## Watch-files: designing from your editor

- `aider --watch-files` watches all files in the repo for one-liner
  comments (`# ...` or `// ...`) that start or end with `AI`, `AI!`
  or `AI?`:
  - `AI` — Aider takes note of the comment as context.
  - `AI!` — implement the instruction in the comment.
  - `AI?` — answer the question, in a reply comment.
- Good for precise local tweaks beside the exact rule
  (`/* tighten hero spacing to 64px AI! */`); keep section-level work
  in the terminal chat where modes and file scoping are explicit.
- Watch mode honours subtree limits and can run alongside normal
  terminal chat.

## Images, web pages and voice

- **Images:** `/add screenshot.png`, `/paste` from the clipboard, or
  name image files on the launch command. Vision-capable models read
  screenshots of pages you want built or fixed. A screenshot of the
  broken mobile hero beats a paragraph describing it.
- **Web pages:** `/web <url>` scrapes a page, converts it to markdown
  and sends it in a message — reference sites, library docs newer
  than the model's training. Including a URL in a chat message also
  gets it scraped and read.
- **Voice:** `/voice` records and transcribes spoken instructions
  (`--voice-format`, `--voice-language` configure it). Useful for
  long briefs; check the transcript before it edits.

## Headless runs

- `--message "<prompt>"` and `--message-file <file>` run one prompt
  and exit. Right for scripted checks (contrast audit, SEO pass);
  wrong for choosing a register.
- There is no JSON output mode. Automation should read the resulting
  commits and files, not parse chat text.
- Chat history is kept in `.aider.chat.history.md`;
  `--restore-chat-history` resumes it. Treat the history file as
  local state, not a deliverable.

## File map for a design project

```text
your-project/
  CONVENTIONS.md            # brief, tokens, never-dos (read-only)
  .aider.conf.yml           # read:, model:, lint/test settings
  .env                      # API keys (never committed)
  index.html                # /add when editing
  styles.css                # /add when editing
  aider-design/             # this skill folder (wherever you keep it)
    SKILL.md                # loaded read-only in Aider, native elsewhere
    references/
      awwwards-templates.md
      design-system.md
      patterns.md
      aider-workflow.md
    scripts/
      check-contrast.py
```

## Session recipe (one landing page)

1. Clean git tree. Launch with the brief, the skill and the two files
   this page needs:

   ```bash
   aider --read CONVENTIONS.md --read path/to/aider-design/SKILL.md index.html styles.css
   ```

2. `/ask` — agree the section order and register; no edits yet.
3. `/architect` for the hero layout call; `code` mode for the rest,
   one section per turn, `/diff` after each, `/undo` anything weak.
4. `/add screenshot.png` when a section looks wrong; `/web <url>` for
   a reference mechanism, restyled, never copied.
5. `/run python3 scripts/check-contrast.py "#111111" "#fafafa"` for
   every text/background pair; look at 390px, 768px, 1440px in a real
   browser before calling it done.
