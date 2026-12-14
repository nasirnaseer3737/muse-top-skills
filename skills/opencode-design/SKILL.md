---
name: opencode-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with an OpenCode workflow (open-source terminal, desktop and web agent: Build and Plan agents switched with Tab, AGENTS.md project memory with CLAUDE.md fallback, skills in .opencode/skills plus .claude/skills and .agents/skills compatibility, opencode.json permissions, custom agents and commands in .opencode/, MCP servers, plugins, opencode run headless). Use when the user asks to design, redesign or improve a website or landing page in OpenCode, or asks for an OpenCode design workflow."
license: MIT
compatibility: Agent Skills standard — works in OpenCode (.opencode/skills, .claude/skills or .agents/skills project; ~/.config/opencode/skills, ~/.claude/skills or ~/.agents/skills global), plus Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills), Zed (.agents/skills), JetBrains Junie (.junie/skills or .agents/skills) and other agents that read SKILL.md.
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); OpenCode workflow verified 2026-12-14 — open-source MIT agent (anomalyco/opencode, formerly sst/opencode), terminal TUI plus desktop, web and mobile surfaces, OpenCode 2 current with OpenCode 1 still documented (v1 docs kept at opencode.ai/v1/docs), 200+ providers via /connect plus free models and OpenCode Go, Build (full tools) and Plan (edits denied except plan files) primary agents switched with Tab, general/explore subagents, AGENTS.md primary with CLAUDE.md fallback (AGENTS.md wins if both exist), skills discovered in .opencode/skills + .claude/skills + .agents/skills and global equivalents, loaded on demand via the native skill tool, permission config in opencode.json (V1 grouped by tool, V2 ordered permissions array, last match wins), custom agents/commands as Markdown in .opencode/agents and .opencode/commands, MCP servers, JS/TS plugins, opencode run headless (opencode.ai homepage and docs: skills, permissions, config, migrate-v1; verified 2026-12-14)"
---

# OpenCode Design

Design a website the way the best sites on the internet do it — from the terminal, with any model you choose. OpenCode is an open-source (MIT) coding agent: a fast terminal UI, a desktop app with sessions, tabs, diffs and a built-in browser, a web interface, and a headless mode for scripts and CI. It is not tied to one model vendor — connect 200+ providers with `/connect`, start on the free models with no account, or use OpenCode Go. The page you design is real HTML, CSS and JavaScript in a real project; the agent edits across files, runs the dev server and the checks, and every change lands as a diff. The goal is a live, fast, responsive page a visitor can act on, not a pretty mockup.

Two facts shape the workflow. First, there are two release lines in late 2026: **OpenCode 2** is current (`curl -fsSL https://opencode.ai/v2/install | bash`, npm `@opencode/cli`, docs at opencode.ai/docs) and **OpenCode 1** is still documented (`opencode.ai/install`, npm `opencode-ai`, docs at opencode.ai/v1/docs). They share the `opencode` command, so know which one a machine runs before copying a config snippet — permissions changed format between them. Second, OpenCode is permissive by default: tools run without asking until you write `permission` rules. For design work on a real repository, tighten that first (see `references/opencode-workflow.md`).

## When to use

- The user asks for a website, landing page, or page redesign in OpenCode (terminal, desktop, web or IDE extension).
- The user wants a design brief kept in `AGENTS.md` with a reusable skill beside it in `.opencode/skills/`.
- The user wants the same design procedure interactively and headlessly (`opencode run` in CI or a script).
- The user wants a custom design agent or slash command (`.opencode/agents/`, `.opencode/commands/`) with scoped permissions.
- The user is bringing a Claude Code setup across — `CLAUDE.md` fallback and `.claude/skills/` discovery make it drop-in.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills), not in a terminal agent.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — 4 questions, answered from the request

Before touching a file, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. Set up the session before building

1. **One brief file.** Run `/init` once — OpenCode scans the repo and writes `AGENTS.md` — then edit it down to what the agent cannot infer: one action, audience, register, tokens, never-dos, plus install/dev/test/build commands. `AGENTS.md` is primary; `CLAUDE.md` is only a fallback, and if both exist locally only `AGENTS.md` is used, so never keep the brief split across both. Global defaults live in `~/.config/opencode/AGENTS.md`; extra instruction files can be listed in `opencode.json` under `instructions`.
2. **Plan agent to explore, Build agent to build.** Press `Tab` to cycle agents. Plan restricts edits (plan files only) — use it to find where tokens live, which template renders the hero, and to agree the section plan before code. Build has full tools — one page or one section per task, with content, hierarchy, constraints and reference styles stated. Never ask for a whole site in one vague prompt.
3. **Attach context, do not paste it.** `@` fuzzy-searches files to attach; a message starting with `!` runs a shell command and injects its output (`!npm test`). A reference screenshot attached beats a paragraph describing one.
4. **Permissions before the first edit.** In `opencode.json`, allow the safe repeats (dev server, tests, the contrast script), set `ask` for edits outside the project and for web fetches, and `deny` what design work never needs. Rules are pattern-matched with the last match winning; V1 groups them by tool under `permission`, V2 uses one ordered `permissions` array — check the version before pasting. A line in `AGENTS.md` is weighed by the model; a permission rule is enforced.
5. **Commit before a risky change.** A redesign or token change gets a Git commit first, so a bad direction is one revert away. `/undo` and `/redo` roll agent edits back inside a session; Git is the durable version.
6. **Pick the model for the decision.** `/models` switches provider/model mid-session. Spend a frontier model on register, hierarchy and copy decisions; a cheaper or local model is fine for mechanical spacing and token passes.
7. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. The agent is fast at layout; it does not know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity.

### 4. Structure — the section order that converts

For a business or landing page, use this order unless the user asks otherwise:

1. Nav (logo left, 3–5 links, one CTA right — never more)
2. Hero (promise headline + one supporting line + one primary CTA + proof)
3. Proof (logos, numbers, or one testimonial — immediately after the hero)
4. Problem → solution (the visitor's pain, in their words, then the fix)
5. Product / services (3–6 items max, scannable)
6. How it works (3 steps, no more)
7. Testimonial or case (one strong one beats five weak ones)
8. Pricing or offer (if it exists — show the price, hiding it loses trust)
9. FAQ (the 3–5 real objections)
10. Final CTA (repeat the hero's promise, same button)
11. Footer (contact, links, nothing flashy)

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section as semantic HTML (`<header>`, `<section>`, `<footer>`) inside a container (max-width 1200–1280px) so the layout holds at every breakpoint.

### 5. Layout — tokens first, then flexbox and grid

- **Custom properties for tokens:** colours, type sizes and spacing live in CSS custom properties (`--color-accent`, `--space-4`) on `:root`. One edit updates the whole site; hard-coded values are how designs drift.
- **Classes first:** style with classes, never inline styles on single elements. A reused `btn-primary` beats ten one-off buttons; modifiers carry only the differences.
- **Box model:** `box-sizing: border-box` globally; relative units (%, rem, vw) where things should flex, pixels where they must not.
- **Flexbox for flow:** nav links, card rows, form fields, a hero's headline + line + button. Direction, gap, alignment and wrap go on the parent.
- **Grid for repeated content:** service cards, portfolio index, pricing row — shared tracks and gaps on the parent. One deliberate grid break per page, not five.
- **Spacing:** one base unit, 4px or 8px, never deviating. Section padding 80–120px desktop, 48–64px mobile.
- **Hierarchy:** one dominant element per screen — headline first, CTA second, everything else after.
- **Scannable:** short paragraphs (2–3 lines), real subheads, bullets for lists.

### 6. Typography — type does the work

Typography is the single biggest differentiator between a good page and a great one.

- **Families:** at most two — one display face for headings, one for body/UI. One neo-grotesk (Inter, Neue Montreal, Suisse, Sora, Manrope) can carry almost everything; add ONE contrasting voice only if the register earns it: a high-contrast serif for editorial, or a mono for data/labels.
- **Scale:** pick a ratio and keep it — 1.25, 1.333, 1.5 or 1.618. Example scale (8px base): display 96–160px hero, H1 64–80px, H2 40–48px, H3 24–32px, body 16–18px, small/labels 12–14px.
- **Classes for type:** every size in the scale is a class (`.h1`, `.body-lg`) bound to type variables.
- **Display type:** large and confident — hero headlines 64px and up on desktop, tracking −0.02em to −0.05em, line-height 0.85–1.05.
- **Body text:** line-height 1.5–1.7, max 65–75 characters per line. Never below 16px.
- **Labels:** small caps or mono at 11–13px for eyebrows, nav, captions.
- **Never:** more than two families, all-caps body text, letter-spacing tweaks without a deliberate reason, or a system font for display headings.

### 7. Colour — commit, don't decorate

- **Rule:** 60% dominant (usually a neutral — white, off-white, near-black), 30% secondary, 10% one accent. One accent colour, used for the CTA and nothing else that competes with it.
- **Source of colour:** monochrome plus imagery is a complete palette. Or commit to ONE bold field colour (a deep red, an acid green) and let everything else stay quiet. Half-committed colour — pale gradients everywhere — reads as generic AI output.
- **Variables:** hold colours in CSS custom properties; classes use variables, never hard-coded values.
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — run `python3 scripts/check-contrast.py "#111111" "#fafafa"` (allowlist it in permissions once); it checks the same pairs the visitor will see live.
- **Never:** flat rainbow linear gradients, pure #000 on pure #fff for long body text (use #111 on #fafafa or similar), or more than one accent colour fighting the CTA.

### 8. Components — one component, every state

- **Components, not copies:** build a component once (nav, button, card, footer) and reuse it everywhere. Editing the component updates every instance. Keep variant axes orthogonal — type, size, state.
- **Variants:** alternate appearances of one component — a button with Primary, Secondary and Outline variants; a card with Default and Featured; a nav with Desktop and Mobile.
- **Hover and press states:** every primary CTA gets a hover state (fill flood, scale 1.02, or arrow slide) and a press state.
- **Naming:** purpose-based — `btn-primary`, `card-service` — never `btn-blue` or `big-card`.
- **Buttons:** one primary style (solid accent, white text, 12–16px padding, 8px radius unless the register says sharp), one ghost/secondary. The primary button appears once per section at most.
- **Cards:** quiet borders or soft shadow — pick one, never both. Same radius, same padding, same image ratio across all cards.
- **Images:** real photography or real product shots beat stock. Every image gets an `alt` text that says what is in it. One image ratio per section.
- **Social proof:** a face, a name, a company, one sentence. Anonymous quotes with no source are decoration, not proof.
- **Forms:** ask for the fewest fields that complete the job. Every extra field costs conversions.
- **Dependencies counted:** reach for a library or framework only when plain CSS/JS genuinely cannot do it, and keep dependencies named in the project manifest.

### 9. Motion — one effect per scroll, and it must earn its place

Motion in code is CSS transitions and animations, plus IntersectionObserver or a small animation library for scroll effects.

- **Triggers:** page load, scroll into view, click, hover, pointer move, scroll position. Pick the trigger that matches the moment, not the flashiest one.
- **Rules:** one motion idea per section, never three. Hero: one entrance (fade + slight rise, 0.6–0.8s). Scroll: stagger cards by 60–90ms, never all at once. The CTA never animates in late — it must be visible the moment the section appears.
- **Tailor to breakpoints:** a hover effect that works on desktop does nothing on a phone, so give touch users the same information without the hover.
- **Respect motion:** honour `prefers-reduced-motion` in CSS; the page must still read with motion off.
- **Never:** parallax on body text, infinite loops on the hero, or an animation that delays the one action.

### 10. Content that repeats becomes data, not copy-paste

If the same kind of content appears more than twice (blog posts, team members, services, case studies, products), it is data, not copy-pasted sections:

- **One source of truth:** hold the items in one data file (JSON, a database table, or a CMS collection if the site has one) and render them from one template.
- **Fields first:** define the fields (title, image, date, link, excerpt) before adding items.
- **Slugs:** every item gets a readable URL slug.
- **Check three real items:** add three real items, render the list and the single-item page, and check both before calling the structure done.

### 11. Responsive + accessibility + publish — never call it done from the terminal alone

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet.
- **Check three widths:** 390px, 768px, 1440px — in a real browser (the desktop app's built-in browser counts; the terminal does not). No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Staging first:** look at it on a real phone and a real desktop. Review the final diff (desktop diff view, or `git diff`) before committing; read the commit message before accepting it.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## OpenCode notes

- **The terminal is the workshop, not the design:** sessions, diffs and shell output live in the TUI; the design lives in real files and is judged in a browser. Build in files, never as pasted text in chat, and review each session's diff before accepting it.
- **Know your version line:** OpenCode 2 is current (`opencode.ai/v2/install`, npm `@opencode/cli`, docs at opencode.ai/docs); OpenCode 1 (`opencode.ai/install`, npm `opencode-ai`, docs at opencode.ai/v1/docs) is still in wide use and tutorials mostly describe it. Existing `.opencode/` agents, commands and skills keep working across the migration; the permission format and some action names changed (`bash` → `shell`, `task` → `subagent`, `write`/`patch` → `edit` in V2). Check `opencode --version` before copying config from the web.
- **Install the skill where OpenCode looks:** project skills at `.opencode/skills/opencode-design/` (OpenCode-native), or the shared `.agents/skills/opencode-design/` / `.claude/skills/opencode-design/` compatibility paths OpenCode also discovers; global at `~/.config/opencode/skills/`, `~/.agents/skills/` or `~/.claude/skills/`. OpenCode walks from the working directory up to the git worktree root, so a skill at the repo root covers subdirectories. Skills load on demand via the native `skill` tool — the description is the advertisement, so keep it sharp; a skill with no description is not advertised. `metadata.opencode/autoinvoke: false` (or `disable-model-invocation: true`) hides a skill from the model's list while keeping it loadable explicitly. Prefer one shared `.agents/skills/` copy over three drifting ones.
- **Brief is constraints, skill is procedure:** `AGENTS.md` loads every session, so keep it short — brief, tokens, never-dos, commands. This step-by-step procedure lives in the skill and loads only when needed. `CLAUDE.md` is a fallback only: if `AGENTS.md` exists, `CLAUDE.md` is ignored locally. Extra instruction files go in `opencode.json` under `instructions`; personal, gitignored notes can ride along the same way.
- **Build plans, Plan explores:** Build (default) has full tools; Plan denies edits except plan files, so exploring and agreeing the design costs nothing. Subagents (`general`, `explore`, or your own) are invoked by the primary agent or with `@name` — delegate a token audit or a reference sweep, keep hierarchy decisions in the primary session. A custom design agent is one Markdown file in `.opencode/agents/` with its own model and permission scope (`mode: primary`, `subagent` or `all`); `opencode agent list` shows what loaded.
- **Commands make the routine repeatable:** a Markdown file in `.opencode/commands/` becomes a slash command (`/design-check`), with `$ARGUMENTS` for input and `!`-lines injecting shell output. Turn the step-11 checks into a command instead of re-typing them; `opencode run --command design-check` runs the same check headlessly in CI.
- **Permissions are the guardrail, and defaults are permissive:** by default tools run without asking. Write `permission` rules in `opencode.json` before letting the agent touch a real repo: allow dev/test/contrast commands, ask on edits outside the project and on web fetches, deny the rest. Last matching rule wins; per-agent overrides go in the agent's frontmatter or under `agents.<id>` in config. Skill access itself is permissioned by name pattern (`allow` / `ask` / `deny`).
- **MCP and plugins extend, they do not bypass:** MCP servers (configured in `opencode.json`, managed with `opencode mcp`) give the agent component-library or design-system lookups; name the habit in `AGENTS.md` — "Before writing UI, look up the component" — so the agent actually calls it. Lifecycle hooks are in-process JS/TS plugins in `.opencode/plugins/`, not shell scripts; a plugin cannot widen a permission you denied.
- **Headless for checks, interactive for judgment:** `opencode run` sends one prompt without the TUI (`--agent`, `--model`, `--command` all apply) — right for contrast/SEO/responsive audits in CI, wrong for choosing a register. `/share` creates a session link manually; sharing is off unless you ask.
- **Invoke:** OpenCode picks this skill up from its description when the user asks for OpenCode design work. Install the folder at `<project>/.opencode/skills/opencode-design/` or `<project>/.agents/skills/opencode-design/` — or install it straight from GitHub with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/opencode-design/` into place.
- **One file first:** for multi-file work, build one file/section first and verify it before the rest.

## Do not

- Do not copy another site's layout, colours, fonts or copy as seen — take the mechanism, restyle it.
- Do not use lorem ipsum or placeholder copy in a delivered design; write real, short copy or say what copy is still needed.
- Do not add a section, colour, font or animation because it looks impressive — every element must serve the one action.
- Do not ship a site you have not looked at in a real browser at mobile width.
- Do not build components with hard-coded values — every visual property binds to a CSS custom property, or the site will drift.
- Do not ship a half-built content structure — define fields, add three real items, check the list and single-item page, then publish.
- Do not use a library or framework for something plain CSS and a few lines of JavaScript already do — it hides behaviour and adds weight.
- Do not mix mobile-first and desktop-first breakpoints in one stylesheet — pick one direction and keep it.
- Do not keep the brief in both `AGENTS.md` and `CLAUDE.md` — with `AGENTS.md` present, `CLAUDE.md` is ignored, so the copy you edit may be dead text.
- Do not run design work on default permissions in a real repository — tools run without asking until you write `permission` rules.
- Do not paste V1 permission config into a V2 install (or the reverse) without converting — the format and action names changed; check the version first.
- Do not commit secrets to project `opencode.json` or `.opencode/` — it is committable by design; provider keys belong in `/connect` auth storage or environment variables.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/opencode-workflow.md` — version lines (V2 current, V1 documented), surfaces, Build/Plan agents, `AGENTS.md` rules, skills discovery, permissions in both formats, custom agents and commands, MCP, plugins, headless runs, and the file map.
