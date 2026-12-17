---
name: roo-code-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Roo Code workflow (modes as permission sets — Architect plans in Markdown only, Code builds, Ask reviews read-only, Debug traces layout bugs, Orchestrator splits sections into subtasks; custom design mode in .roomodes, rules in .roo/rules and .roo/rules-{slug}, skills in .roo/skills, auto-approve categories with command allow/deny lists, shadow-git checkpoints, .rooignore, MCP in .roo/mcp.json). Use when the user asks to design, redesign or improve a website or landing page in Roo Code or its Zoo Code fork, or asks for a Roo Code design workflow."
license: MIT
compatibility: "Agent Skills standard — Roo Code reads .roo/skills (highest priority) and .agents/skills in a workspace, ~/.roo/skills and ~/.agents/skills globally, plus mode-specific .roo/skills-{mode}/ folders; the same folder also works in Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills), Cline (.cline/skills), OpenCode (.opencode/skills or .agents/skills) and other agents that read SKILL.md. Note — Roo Code itself was shut down on 2026-05-15 (final release v3.54.0, repository archived); this skill serves existing installs and the Zoo Code community fork, which reads the same .roo/ files unchanged."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Roo Code workflow verified 2026-12-17 — open-source Apache-2.0 VS Code agent forked from Cline in Oct 2024, shut down 2026-05-15 at v3.54.0 with the repository archived and the team moving to the Roomote cloud agent; five built-in modes as tool-group permission sets (Code read/edit/command/mcp, Ask read/mcp only, Architect read/mcp plus Markdown-only edit, Debug full access with diagnostic instructions, Orchestrator no tools except new_task delegation), custom modes in .roomodes or custom_modes.yaml with slug, roleDefinition, groups and file-regex restrictions, sticky per-mode models, rules in .roo/rules plus mode rules in .roo/rules-{slug} with .roorules fallbacks and AGENTS.md auto-loaded, skills in .roo/skills and .agents/skills with mode-specific variants, auto-approve categories with allowed/denied command prefix lists, shadow-git checkpoints on by default, .rooignore, codebase indexing, context condensing, MCP in .roo/mcp.json or global mcp_settings.json; successors Zoo Code (community fork, reads .roomodes and .roo/ unchanged), Kilo Code and Cline (frozen official docs at roocodeinc.github.io plus 2026 Roo Code guides and migration references checked 2026-12-17)"
---

# Roo Code Design

Design a website the way the best sites on the internet do it — with the agent's permissions matched to the phase of work. Roo Code was an open-source (Apache-2.0) AI coding agent inside VS Code, forked from Cline in October 2024. Its defining idea was **modes**: not just personas, but permission sets. Each mode carries its own instructions, its own model, and a bound set of tool groups — `read`, `edit`, `command`, `mcp` — so the agent that plans your page physically cannot touch your source files, and the agent that reviews it cannot edit anything at all.

**Status, honestly:** the Roo Code extension was shut down on 15 May 2026. The final release is v3.54.0, the repository is archived and read-only, the Cloud and Router services are gone, and the team moved to a cloud agent called Roomote. The frozen extension still runs if you have it, but it receives no updates and no security fixes. This skill is written for two audiences: people still running that frozen install, and people on **Zoo Code**, the community fork the Roo README itself points to, which reads `.roomodes` and the whole `.roo/` folder unchanged. If you are starting fresh, start on Zoo Code, Kilo Code or Cline (see the matching skills) and keep this skill's design system — the files carry over.

Install this skill where Roo Code (or Zoo Code) looks for it:

```text
<workspace>/.roo/skills/roo-code-design/SKILL.md   (project, highest priority)
~/.roo/skills/roo-code-design/SKILL.md             (global, all projects)
<workspace>/.agents/skills/roo-code-design/        (cross-agent, shared with other tools)
```

Mode-specific folders work too — `.roo/skills-code/` loads only in Code mode. Skills load on demand: the name and description sit in context, the body loads when a request matches the description, and bundled references load only when needed. The `name` must match the folder exactly (1–64 lowercase letters, numbers and hyphens) and the description must stay within 1,024 characters, or the skill silently never triggers.

## When to use

- The user asks for a website, landing page, or page redesign while working in Roo Code or Zoo Code.
- The user wants the design planned in Architect mode (Markdown only) before any source file changes.
- The user wants a custom design mode with file restrictions — for example, edits limited to CSS and templates.
- The user wants mode-specific rules, checkpoints and approval categories while an agent restyles a real project.
- The user is migrating a Roo Code setup to Zoo Code, Kilo Code or Cline and wants the design workflow preserved.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills).
- The user is choosing a new agent from scratch with no Roo history — point them at a maintained tool first.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — 4 questions, answered from the request

Before touching a file, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. One mode per phase — permissions do the policing

Roo's five built-in modes map onto design work almost exactly:

1. **Architect plans.** Architect can read, search and use MCP, but its `edit` group is restricted to Markdown files. Ask it for the register, the section order, the token list and the file plan, written into a `design-plan.md`. It cannot drift into building early — the toolset forbids it. Push back here; correcting a plan costs a sentence.
2. **Code builds.** Code mode has all four tool groups and no restrictions. Build one section per task so each checkpoint is one reviewable section. Switch with the dropdown beside the chat input, a slash command (`/code`, `/architect`, `/ask`, `/debug`, `/orchestrator`), or Cmd+. / Ctrl+. to cycle.
3. **Ask reviews.** Ask has `read` and `mcp` only — no edits, no commands. Use it for the cold read: hierarchy, contrast pairs, heading order, "does the hero promise read in one breath?" A reviewer that cannot fix things reports honestly instead of quietly patching.
4. **Debug traces.** Debug has full access like Code, but its instructions force method: reflect, narrow the cause, add logging, confirm before fixing. That is the right temperament for a layout bug — the overflowing hero, the sticky nav that jumps — where guessing wastes three edits.
5. **Orchestrator splits.** Orchestrator has no tools except `new_task` delegation (the Boomerang pattern): it breaks a redesign into subtasks, hands each to the right mode with its own context, and collects the results. Use it for multi-page work, not a single landing page — delegation overhead is real tokens.
6. **A custom design mode beats all five.** Define one in `.roomodes` at the project root (YAML preferred — regex needs no double-escaping; global modes live in `custom_modes.yaml`). Give it a slug such as `design`, a role definition carrying this skill's rules, and an `edit` group restricted by file regex to stylesheets and templates — `\.(css|scss|html)$` — so a design pass cannot rewrite application logic. Its rules live in `.roo/rules-design/` and load only in that mode. Commit `.roomodes` so the team shares the mode; Zoo Code reads it unchanged.
7. **Sticky models spend intelligence where it matters.** Each mode remembers the last model used with it. Put a strong reasoning model on Architect and your design mode, a fast cheap one on Code for spacing tweaks. Switching modes switches models automatically.
8. **Rules are always on; the skill is on demand.** Short permanent constraints go in `.roo/rules/` (every file, read recursively, alphabetical), mode-only constraints in `.roo/rules-{slug}/`, with `.roorules` and `.roorules-{slug}` as single-file fallbacks when the folders are empty. Workspace rules beat global `~/.roo/rules/` on conflict. Roo also auto-loads `AGENTS.md` from the workspace root (setting `roo-cline.useAgentRules`, on by default) — put the constraints every tool should obey there, because AGENTS.md is the file that survives your next tool switch.
9. **Approve deliberately.** Out of the box Roo asks before reads, edits, commands and MCP calls; auto-approve is off until you turn it on, per category — reads, edits, commands, browser, MCP, mode switches, subtasks, follow-up questions. The docs rate edits and commands high risk, and Roo's own advisory history shows why: an auto-approved `npm install` default and command-prefix matching bugs both let unintended commands run. Auto-approve reads freely, edits only with checkpoints on, and commands never without an allowlist you wrote. Command lists are prefix-based (`roo-cline.allowedCommands` / `deniedCommands`, longest match wins, deny wins ties) — a `*` entry allows everything; never use it.
10. **Checkpoints are the safety net.** On by default, Roo snapshots the workspace into a shadow Git repository — independent of your real history, untracked files included; Git must be installed, and nested repositories can disable the feature. Restore files only (keep the conversation) or files and task together, and inspect the diff per checkpoint before restoring. Checkpoints are not a backup and do not replace real commits.
11. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. Modes police permissions; they do not know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. Mention the reference with `@file` or attach an image — a vision-capable model reading the real page beats a paragraph describing it.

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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section as semantic HTML (`<header>`, `<section>`, `<footer>`) inside a container (max-width 1200–1280px) so the layout holds at every breakpoint. Agree this order in Architect mode; build one section per Code task.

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
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — run `python3 scripts/check-contrast.py "#111111" "#fafafa"` as a terminal command in Code mode so the result lands in the task. It checks the same pairs the visitor will see live.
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
- **Check three widths:** 390px, 768px, 1440px — in a real browser. Roo's browser tool can drive a page, but it does not replace looking at the page yourself. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Staging first:** look at it on a real phone and a real desktop. Review the final checkpoints' diffs before committing; checkpoints are not Git and do not replace a real commit.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Roo Code notes

- **Modes are permission sets first, personas second.** Ask cannot edit, Architect edits Markdown only, Orchestrator only delegates. Design work exploits that directly: plan where source is untouchable, build where everything is allowed, review where nothing can be patched. A custom design mode with a file-regex restriction is the strongest version — the agent cannot rewrite logic during a restyle even if the prompt goes wrong.
- **The frozen-build warning is real.** Roo Code shut down on 2026-05-15 at v3.54.0; every model API and VS Code release since then moved on without it, and its advisory history (auto-approve command matching, `.rooignore` symlink bypass, MCP config writes) will not be patched in Roo itself. Keep auto-approve off for commands, audit `alwaysAllow` lists, and plan the move: **Zoo Code** reads `.roomodes`, `.roo/rules/`, `.roo/mcp.json` and `.rooignore` unchanged and imports exported Roo settings; **Kilo Code** converts modes to agent files via its wizard (`.roomodes` → `.kilocodemodes`, rules to `.kilo/rules/`, MCP to `.kilocode/mcp.json`); **Cline** takes rules into `.clinerules/` or `AGENTS.md` but has no custom modes, only Plan and Act. API keys rarely carry over — budget re-entering them.
- **Rules, skills, commands — three different jobs.** Rules in `.roo/rules/` (plus `.roo/rules-{slug}/` per mode) load on every task: short constraints, committed. Skills in `.roo/skills/` load when the description matches: longer procedures, progressive disclosure. Custom slash commands in `.roo/commands/` (filename becomes the command name) save a repeatable prompt — a responsive-check pass, a contrast audit. Do not stuff a procedure into rules; it taxes every task.
- **Context hygiene keeps quality up.** `@file`, `@folder` and `@problems` mentions for exact context; `.rooignore` keeps secrets, build output and huge assets out of the agent's view entirely (gitignore-style). Codebase indexing (embeddings + Qdrant) gives semantic search on large repos; intelligent context condensing summarises history near the limit so long redesigns survive — but a condensed summary is not the plan, so keep the design plan in a Markdown file Architect wrote, where condensing cannot lose it.
- **MCP adds tools, name them in the prompt.** Project servers live in a committable `.roo/mcp.json`, global ones in `mcp_settings.json` in extension storage; both use an `mcpServers` object over STDIO, Streamable HTTP or legacy SSE, with per-server `alwaysAllow`, `disabled` and `disabledTools`. A design-system or docs server, a browser server, a database of real content — each becomes a tool, still behind approval unless you auto-approve it. Audit `alwaysAllow: ["*"]` before trusting it near production data; `.roo/mcp.json` can declare commands, so treat writes to it as code execution.
- **Bring your own model, watch the meter.** Roo was model-agnostic — Anthropic, OpenAI, Google, Bedrock, Vertex, OpenRouter, or local models via Ollama/LM Studio — with prompt, cost and context usage visible. Modes, orchestration, indexing and condensing all spend tokens on your provider account; sticky per-mode models are the cost lever. The Roo Code Router and Cloud are gone with the shutdown, so provider keys are now the only route.
- **Invoke:** ask Roo (or Zoo) to design a page and the skill triggers by description. Elsewhere, install the folder at `<project>/.agents/skills/roo-code-design/` or the matching native path — or install it straight from GitHub with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/roo-code-design/` into place.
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
- Do not plan a redesign in Code mode and let full access improvise the register — plan in Architect, where source files are untouchable.
- Do not auto-approve commands, use a `*` command allowlist, or leave `alwaysAllow: ["*"]` on an MCP server near real data — Roo's own advisories show how those settings bite.
- Do not treat the frozen Roo build as maintained software — no updates, no security fixes since 2026-05-15; move to Zoo Code, Kilo Code or Cline and keep the `.roo/` files as the portable layer.
- Do not put API keys in `.roo/rules/`, `.roomodes`, skills or any committed file — provider keys belong in the extension's settings, never in the repo.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/roo-code-workflow.md` — the shutdown and successors, the five modes as permission sets, custom design mode in `.roomodes`, rules/skills/commands file map, auto-approve and command lists, checkpoints, `.rooignore`, indexing and condensing, MCP, and the migration table.
