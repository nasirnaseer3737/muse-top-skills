---
name: kilo-code-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Kilo Code workflow (Plan agent writes only .kilo/plans, Code builds, Ask reviews read-only, Debug traces layout bugs, custom design agent in .kilo/agents, rules via instructions in kilo.jsonc plus AGENTS.md, skills in .kilo/skills, per-tool allow/ask/deny permissions, snapshots, Agent Manager worktrees, MCP under the mcp key in kilo.jsonc). Use when the user asks to design, redesign or improve a website or landing page in Kilo Code (VS Code, JetBrains or CLI), or asks for a Kilo Code design workflow."
license: MIT
compatibility: "Agent Skills standard — Kilo Code reads .kilo/skills and .agents/skills in a workspace, ~/.kilo/skills and ~/.agents/skills globally, plus .claude/skills when Claude Code Compatibility is on, and extra sources via skills.paths / skills.urls in kilo.jsonc; the same folder also works in Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills), Cline (.cline/skills), OpenCode (.opencode/skills or .agents/skills) and other agents that read SKILL.md."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Kilo Code workflow verified 2026-12-18 — MIT open-source agent for VS Code, JetBrains and CLI, Kilo CLI forked from OpenCode and the current extension built on that CLI, legacy Roo-derived extension end-of-life 2026-07-31, modes renamed agents (code full access, ask read-only, plan read-only except .kilo/plans, debug full access, orchestrator deprecated in favour of task subagents), custom agents as Markdown with YAML frontmatter in .kilo/agents or the agent key in kilo.jsonc, rules via the instructions key in kilo.jsonc pointing at .kilo/rules files plus uppercase AGENTS.md auto-loaded with nested files loaded on read, skills in .kilo/skills and .agents/skills with slash-command invocation and /reload, per-tool allow/ask/deny permissions defaulting to allow for most tools with .env and external_directory prompting, doom_loop guard, snapshots on by default in a dedicated Git repo outside the project, Agent Manager worktree sessions in VS Code, task subagents sharing the parent directory, MCP under the mcp key in kilo.jsonc with local/remote types, 500+ models via Kilo Gateway at provider rates or BYOK, Auto Model tiers, kilo run --auto headless (Kilo docs via kipt.me guide following docs as of 2026-10-26 and codetycoon.dev review reading README/docs/pricing on 2026-12-12, both checked 2026-12-18)"
---

# Kilo Code Design

Design a website the way the best sites on the internet do it — with the right agent for each phase and permissions you set on purpose. Kilo Code is an MIT-licensed open-source coding agent that runs in VS Code, JetBrains IDEs and the terminal, all on one engine: the Kilo CLI, itself a fork of OpenCode. What used to be called modes are now **agents** — Code, Ask, Plan, Debug — each with its own prompt, model choice and tool access. It is model-agnostic: 500+ models through the Kilo Gateway at provider rates, or your own keys.

**Which Kilo you have matters.** The current extension is the 2026 rebuild on the CLI core. The older Roo-derived extension (Architect mode, `.kilocodemodes`, `.kilocode/mcp.json`, auto-approve lists) reached end of life on 31 July 2026 and lives in an archived legacy repo. Tutorials describing Architect mode or `.kilocodemodes` describe that dead product. This skill targets the current agents/`kilo.jsonc` world; legacy config files are converted on startup, so back up first and re-check the result.

Install this skill where Kilo Code looks for it:

```text
<workspace>/.kilo/skills/kilo-code-design/SKILL.md   (project)
~/.kilo/skills/kilo-code-design/SKILL.md             (global, all projects)
<workspace>/.agents/skills/kilo-code-design/         (cross-agent, always loaded)
```

With Claude Code Compatibility on, `.claude/skills/` loads too; extra folders and URLs go in `skills.paths` / `skills.urls` in `kilo.jsonc`. Kilo reads only skill metadata at startup and loads the body when a task matches the description; every loaded skill also appears as a slash command, and `/reload` picks up edits without ending the session. The `name` must match the folder (1–64 lowercase letters, numbers and hyphens) and the description must stay within 1,024 characters, or the skill silently never triggers.

## When to use

- The user asks for a website, landing page, or page redesign while working in Kilo Code.
- The user wants the design planned first — Plan agent, plan file in `.kilo/plans/` — before any source file changes.
- The user wants a custom design agent with its own model and permissions in `.kilo/agents/`.
- The user wants parallel design passes isolated in Agent Manager worktrees, or a headless `kilo run` design check.
- The user is migrating a Roo Code or legacy Kilo setup and wants the design workflow preserved.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills).
- The user is on the legacy extension and cannot update — its Architect/auto-approve workflow is the Roo Code skill's territory, not this one.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — 4 questions, answered from the request

Before touching a file, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. One agent per phase — and set permissions before you build

1. **Plan plans, and can only write the plan.** The Plan agent is read-only except for plan files in `.kilo/plans/` — the old Architect idea, kept. Ask it for the register, section order, token list and file plan; the result is a committable artifact you review before a line of CSS changes. Push back here; correcting a plan costs a sentence.
2. **Code builds.** Code is the default agent with every tool — `read`, `edit`, `glob`, `grep`, `bash`, `task`, `webfetch`, MCP. Build one section per task so each snapshot is one reviewable section. Switch agents with the dropdown, `/agents`, or Cmd+. / Ctrl+. (Tab / Shift+Tab in the CLI).
3. **Ask reviews.** Ask blocks all write operations and allows only read-only commands. Use it for the cold read: hierarchy, contrast pairs, heading order, "does the hero promise read in one breath?" A reviewer that cannot fix things reports honestly instead of quietly patching.
4. **Debug traces.** Debug has full access like Code, but a methodical diagnose-then-fix prompt. That is the right temperament for a layout bug — the overflowing hero, the sticky nav that jumps — where guessing wastes three edits.
5. **Orchestrator is gone; subagents replaced it.** The Orchestrator agent is deprecated and scheduled for removal because Code, Plan and Debug now delegate through the `task` tool themselves. A foreground subagent blocks until it returns; `background: true` lets the parent continue. Critical limit: a subagent shares the parent's directory and does **not** isolate file edits — two background subagents editing the same stylesheet will collide.
6. **Parallel design passes belong in Agent Manager worktrees.** The Agent Manager (VS Code extension, Cmd+Shift+M / Ctrl+Shift+M) runs sessions in isolated git worktrees with their own transcript, terminal and diff panel against the parent branch. That is how you try two hero directions at once safely. It needs a git repository — open the main repo, not an existing worktree checkout. It is an extension feature, not a plain-CLI one.
7. **A custom design agent beats the built-ins.** Drop a Markdown file in `.kilo/agents/` — `design.md` creates a `design` agent — with YAML frontmatter for description, an optional pinned `provider/model`, and `mode: primary`, `subagent` or `all`; the body is the prompt carrying this skill's rules. Or define it under the `agent` key in `kilo.jsonc`. Pin a strong reasoning model to Plan/design and a fast cheap one to Code for spacing tweaks; with 500+ models and mid-task switching, model choice is a cost lever, not a marriage. Auto Model tiers (`kilo-auto/frontier`, `efficient`, `free`) route for you, but the model behind a tier changes server-side — never pin a design result to a tier name.
8. **Rules are always on; the skill is on demand.** Permanent constraints go in files listed under the `instructions` key of `kilo.jsonc` (repo root, or `.kilo/kilo.jsonc` which wins if both exist; global in `~/.config/kilo/kilo.jsonc`, loaded first, project wins on conflict) — typically `.kilo/rules/*.md`. Kilo also auto-loads an uppercase `AGENTS.md` at the project root, and nested `AGENTS.md` files load dynamically when the agent reads that folder; it cannot be switched off on its own, so put the constraints every tool should obey there — AGENTS.md is the file that survives your next tool switch. Legacy `.kilocode/rules/` still loads, but move to `kilo.jsonc`.
9. **Set permissions deliberately — defaults allow almost everything.** Each tool permission is `allow`, `ask` or `deny`, with pattern rules where the last match wins. Out of the box most tools default to `"*": "allow"` for a smooth start; the prompts you get are for reading `.env` files, touching files outside the project (`external_directory`), and the `doom_loop` guard. Unlike Cline, an edit is not gated by default in VS Code (JetBrains prompts for edits by default). For design work set `permission.edit` and `permission.bash` to `ask` until you trust the setup, keep `doom_loop` on `ask` — it pauses a stuck agent repeating a failing action, which is also a cost guard — and note that project `kilo.jsonc` is cached at workspace load: reload the window or start a new CLI session for a changed rule to apply. The shield button toggles runtime auto-approve; `kilo run --auto` approves every prompt a rule does not explicitly deny, shell included — trusted environments and clean worktrees only.
10. **Snapshots are the safety net.** On by default (`"snapshot": true`), Kilo snapshots file state into a dedicated Git repository outside your project, so your real `.git` history is untouched and restoring creates no commits. Revert from chat via the diff badges. Snapshots are not a backup and do not replace real commits.
11. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. Agents police access; they do not know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. Attach a screenshot or point `webfetch` at the real page — a vision-capable model reading the page beats a paragraph describing it.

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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section as semantic HTML (`<header>`, `<section>`, `<footer>`) inside a container (max-width 1200–1280px) so the layout holds at every breakpoint. Agree this order with the Plan agent; build one section per Code task.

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
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — run `python3 scripts/check-contrast.py "#111111" "#fafafa"` through the agent's `bash` tool so the result lands in the task. It checks the same pairs the visitor will see live.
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

### 11. Responsive + accessibility + publish — never call it done from the panel alone

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet.
- **Check three widths:** 390px, 768px, 1440px — in a real browser. Kilo's browser tool can drive a page, but it does not replace looking at the page yourself. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Staging first:** look at it on a real phone and a real desktop. Review the final snapshot diffs before committing; snapshots are not Git and do not replace a real commit.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Kilo Code notes

- **Agents are permission profiles first, personas second.** Ask cannot write, Plan writes only `.kilo/plans/`, Code and Debug can do everything. Design work exploits that directly: plan where source is untouchable, build where everything is allowed, review where nothing can be patched. A custom design agent in `.kilo/agents/` with a pinned model and tightened permissions is the strongest version.
- **Know which Kilo your config describes.** Current: agents, `kilo.jsonc` (`instructions`, `permission`, `mcp`, `agent`, `skills.paths`), `.kilo/skills`, snapshots, Agent Manager. Legacy (end of life 2026-07-31): modes, `.kilocodemodes`, `.kilocode/mcp.json`, auto-approve categories, checkpoints. The extension converts legacy files on startup and Kilo publishes a Roo migration wizard that maps `.roorules` to `AGENTS.md` — back up, convert, then verify against current docs, because the manual migration steps still use older names. API keys rarely carry over; budget re-entering them.
- **Rules, skills, commands — three different jobs.** Rules listed in `instructions` (plus `AGENTS.md`) load on every task: short constraints, committed. Skills in `.kilo/skills/` load when the description matches: longer procedures, progressive disclosure, also invocable as slash commands. Custom commands save a repeatable prompt — a responsive-check pass, a contrast audit. Do not stuff a procedure into rules; it taxes every task.
- **Context hygiene keeps quality up.** `.kilocodeignore` and permission `deny` rules for paths like `coverage/**` keep secrets, build output and huge assets out of the agent's view. Codebase indexing is off by default — Tree-sitter parsing, embeddings in LanceDB or Qdrant, a `semantic_search` tool — and needs an embedding provider plus a toggle; configuring the provider alone does not start it. `/compact` (also `smol` / `condense`) summarises history near the limit so long redesigns survive — but a condensed summary is not the plan, so keep the design plan in the `.kilo/plans/` file Plan wrote, where condensing cannot lose it.
- **MCP adds tools, name them in the prompt.** Servers live under the `mcp` key in `kilo.jsonc` — `"type": "local"` with a command array, `"type": "remote"` with a URL, each with `enabled` — and obey the same permission system under namespaced keys (`github_create_pull_request`, globs like `github_*` work). Clicking Approve Always saves an allow rule; keep wildcards for servers you trust. Every enabled server adds its tool definitions to every request, so disabling unused servers is a direct cost saving. Curated servers install from the Kilo Marketplace, which also carries agents, skills and plugins.
- **Bring your own model, watch the meter.** The software is free and MIT; you pay for inference — Kilo Gateway credits at exact provider rates with no markup plus a 5% fee on credit purchases, Kilo Pass from $19/month with bonus credits, BYOK billed at $0 by Kilo, or local models via Ollama/LM Studio. Auto Free routes to free models (200 requests/hour) but may send prompts to providers that log them — never on a private client codebase. The Cloud Agent bills compute per second ($0.60/hr Small, $1.20/hr Standard, $5 minimum balance, idle sessions deleted after 7 days in beta) on top of inference; it is a metered container, not a server you own. Per-request cost estimates, doom-loop protection and spend limits are the cost levers.
- **Invoke:** ask Kilo to design a page and the skill triggers by description, or call it as its slash command. Elsewhere, install the folder at `<project>/.agents/skills/kilo-code-design/` or the matching native path — or install it straight from GitHub with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/kilo-code-design/` into place.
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
- Do not plan a redesign in the Code agent and let full access improvise the register — plan with Plan, where only `.kilo/plans/` is writable.
- Do not leave default permissions unexamined, wildcard-allow an MCP server near real data, or run `kilo run --auto` outside a trusted environment — defaults allow most tools, and `--auto` approves everything a rule does not deny.
- Do not run parallel subagents against the same files — they share the parent's directory; parallel design passes belong in Agent Manager worktrees.
- Do not follow legacy tutorials blindly — Architect mode, `.kilocodemodes` and auto-approve lists describe the extension that reached end of life on 2026-07-31.
- Do not put API keys in `kilo.jsonc`, rules, agents, skills or any committed file — provider keys belong in Kilo's provider settings, never in the repo.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/kilo-code-workflow.md` — current vs legacy Kilo, the four agents as permission profiles, custom design agent, rules/skills/commands file map, permissions and doom loop, snapshots, subagents vs Agent Manager worktrees, MCP, models and costs, and the Roo/legacy migration table.
