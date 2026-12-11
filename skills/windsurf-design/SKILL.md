---
name: windsurf-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Windsurf / Devin Desktop workflow (the editor formerly called Windsurf — Devin Local agent in Normal, Plan and Ask modes, AGENTS.md and .devin/rules, skills in .devin/skills or .agents/skills, legacy .windsurf paths still read, Tab autocomplete, MCP in .devin/mcp_config.json, worktrees for parallel design passes). Use when the user asks to design, redesign or improve a website or landing page in Windsurf or Devin Desktop, or asks for a Windsurf or Devin design workflow."
license: MIT
compatibility: Agent Skills standard — works in Devin Desktop / Windsurf (.devin/skills, .agents/skills or legacy .windsurf/skills), Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills), AntiGravity (.agents/skills) and other agents that read SKILL.md.
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Windsurf-to-Devin-Desktop transition verified 2026-12-11 — renamed 2026-06-02 (v3.0.12), Cascade removed 2026-09-08 (v3.9.19), Devin Local modes, rules and skills paths, MCP config locations (kipt.me Windsurf guide, docs.spicrawl.com Windsurf page, agentskills.codes config comparison, all checked against Devin docs)
---

# Windsurf Design (Devin Desktop)

Design a website the way the best sites on the internet do it — inside the editor, with the agent beside the code. The page is real HTML, CSS and JavaScript in a real project; the agent reads the whole workspace, edits across files, runs the checks, and you review every diff before it lands. The goal is a live, fast, responsive page a visitor can act on, not a pretty mockup.

> **Windsurf is now Devin Desktop.** Cognition renamed the editor on 2 June 2026 (v3.0.12) — same IDE, same extensions, settings carried over, `windsurf.com` redirects to `devin.ai/desktop`. The Cascade agent was removed on 8 September 2026 (v3.9.19); **Devin Local** is now the only built-in agent, sharing its harness with Devin CLI. Legacy `.windsurf/` folders and `.windsurfrules` are still read, but `.devin/` is the preferred home for new files. This skill is written for Devin Local and notes the legacy Cascade surface where it still matters.

## When to use

- The user asks for a website, landing page, or page redesign in Windsurf or Devin Desktop.
- The user asks for a design workflow built on `AGENTS.md`, `.devin/rules`, or a reusable skill in this editor.
- The user wants parallel design directions compared (worktrees, Agent Command Center).
- The user asks to review or improve an existing coded site in the editor.
- The user is migrating Cascade memories or workflows and wants them as skills.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills), not in a code editor.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — 4 questions, answered from the request

Before touching a file, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. Plan in the editor before building

Devin Local has three modes — use them in order (see `references/windsurf-workflow.md`):

1. **Ask mode** for questions about the existing codebase: where are the tokens, which component renders the hero, what breaks if the nav changes. Read-only, so exploring is free.
2. **Plan mode** for anything bigger than one section: it researches read-only and writes an editable plan to `~/.devin/plans/`. Edit the plan like a brief — section order, register, tokens — then approve it. Add the word `megaplan` to the prompt for a deeper planning pass on a full redesign.
3. **Normal mode** to build: one page or one section per prompt, with content, hierarchy, constraints and reference styles stated. Never ask for a whole site in one vague prompt.
4. **Write the brief into memory** — the one action, audience, register and design tokens go in `AGENTS.md` at the repo root (the recommended always-on rules file), so every session starts from the same rules.
5. **Commit before a risky change** — a redesign or token change gets a Git commit first, or runs in a worktree, so a bad direction never touches the live branch.
6. **Keep judgment human** — register, hierarchy, copy and the one action are yours. The agent is fast at layout; it does not know what the page is for.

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

The site is code, so write it like code (see `references/windsurf-workflow.md`):

- **Custom properties for tokens:** colours, type sizes and spacing live in CSS custom properties (`--color-accent`, `--space-4`) on `:root`. One edit in the editor updates the whole site; hard-coded values are how designs drift.
- **Classes first:** style with classes, never inline styles on single elements. A reused `btn-primary` beats ten one-off buttons; modifiers (`.btn-primary.large`) carry only the differences.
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
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — run `python3 scripts/check-contrast.py "#111111" "#fafafa"` in the editor terminal; it checks the same pairs the visitor will see live.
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
- **Dependencies counted:** reach for a library or framework only when plain CSS/JS genuinely cannot do it, and keep dependencies named.

### 9. Motion — one effect per scroll, and it must earn its place

Motion in code is CSS transitions and animations, plus IntersectionObserver or a small animation library for scroll effects.

- **Triggers:** page load, scroll into view, click, hover, pointer move, scroll position. Pick the trigger that matches the moment, not the flashiest one.
- **Rules:** one motion idea per section, never three. Hero: one entrance (fade + slight rise, 0.6–0.8s). Scroll: stagger cards by 60–90ms, never all at once. The CTA never animates in late — it must be visible the moment the section appears.
- **Tailor to breakpoints:** a hover effect that works on desktop does nothing on a phone, so give touch users the same information without the hover.
- **Respect motion:** honour `prefers-reduced-motion` in CSS; the page must still read with motion off.
- **Never:** parallax on body text, infinite loops on the hero, or an animation that delays the one action.

### 10. Content that repeats becomes data, not copy-paste

If the same kind of content appears more than twice (blog posts, team members, services, case studies, products), it is data, not copy-pasted sections:

- **One source of truth:** hold the items in one data file (JSON, or a CMS collection if the site has one) and render them from one template.
- **Fields first:** define the fields (title, image, date, link, excerpt) before adding items.
- **Slugs:** every item gets a readable URL slug.
- **Check three real items:** add three real items, render the list and the single-item page, and check both before calling the structure done.

### 11. Responsive + accessibility + publish — never call it done from the editor alone

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet.
- **Check three widths:** 390px, 768px, 1440px — in a real browser, not only in the editor preview. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping. Serve the folder (`python3 -m http.server 8000` or the project's dev server) and open it in a real browser.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Staging first:** look at it on a real phone and a real desktop. Every publish is a Git commit; a worktree branch lets a redesign merge back only when approved.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Windsurf / Devin Desktop notes

- **The editor is the workshop, not the design:** Devin Local holds the agent, the terminal, the diffs and the Git history in one window. Build the site in real files, never as pasted text in chat, and review each diff before accepting it.
- **Install the skill where the editor looks:** project skills live at `.devin/skills/windsurf-design/`, `.agents/skills/windsurf-design/` or the legacy `.windsurf/skills/windsurf-design/`; global skills at `~/.config/devin/skills/` or `~/.agents/skills/`. Run it with `/windsurf-design`, or let the agent pick it from the description. The same folder works in Claude Code, Cursor, Codex and AntiGravity — link it into each tool's skills folder.
- **Rules are constraints, skills are procedures:** `AGENTS.md` at the repo root is the recommended always-on rule file (Devin Local also reads `AGENT.md`, `AGENTS.local.md`, `CLAUDE.md`, `.windsurfrules` and Cursor's `.cursor/rules/*.mdc`). Scoped rules go in `.devin/rules/*.md` (legacy `.windsurf/rules/*.md` still read; `.devin/` wins when both exist), each with a `trigger:` of `always_on`, `manual`, `model_decision`, `agent` or `glob`, up to 12,000 characters per file. Global rules live in `~/.config/devin/AGENTS.md`. Put the design tokens and never-do list in rules; put this step-by-step procedure in the skill, where it loads only when needed.
- **Cascade memories and workflows did not carry over:** Devin Local does not persist memories between sessions, and workflows were deprecated in favour of skills. Run the Cascade Migration Wizard (command palette: "Devin: Open Cascade Migration Wizard") to turn old memories and `.windsurf/workflows/` into skills and rules you can read and edit — then review what it created before trusting it.
- **Tab is for typing, the agent is for building:** Tab (Supercomplete) predicts the next edit and cursor jump while you type CSS by hand; Devin Local does multi-file work. Use Tab to refine a value, the agent to build a section — not the other way round.
- **Worktrees compare design directions safely:** run two registers (say Editorial vs Cinematic) as parallel sessions in separate git worktrees from the Agent Command Center, look at both in the browser, merge the winner. The board also runs cloud Devin sessions and third-party agents (Codex CLI, Claude Agent, Gemini CLI and others) through the Agent Client Protocol.
- **Permissions are guardrails, rules are context:** OS-level sandboxing plus deny/ask/allow rules cover file reads and writes, commands, HTTP fetches and MCP tools — deny wins. A rule in `AGENTS.md` saying "never touch the live theme" is weighed by the model; a deny permission is enforced. Put non-negotiables in permissions, guidance in rules.
- **MCP connects the outside world:** servers sit under `mcpServers` in `.devin/mcp_config.json` (project, shared in Git), `.devin/mcp_config.local.json` (local overrides and tokens, gitignored) or `~/.config/devin/mcp_config.json` (user). In Normal mode an MCP call with no matching allow rule asks for approval. A line in `AGENTS.md` — "Before writing UI, look up the component with the shadcn MCP" — makes the lookup the habit for the whole repo. Never commit a token to the shared config.
- **Subagents for the boring checks:** foreground or background helpers with their own conversation can audit alt text, contrast pairs or heading order across pages while you keep designing; custom subagents are markdown files.
- **Invoke:** the agent picks this skill up from its description when the user asks for Windsurf or Devin Desktop design work. Install the folder at `<project>/.devin/skills/windsurf-design/` or `~/.config/devin/skills/windsurf-design/` — or install it straight from GitHub with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/windsurf-design/` into place.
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
- Do not write new rules into `.windsurf/` when `.devin/` exists — the legacy folder is read for compatibility, and split rules drift apart.
- Do not rely on Cascade memories or workflows surviving — migrate them to skills and rules, then delete the old copies.
- Do not commit MCP tokens to `.devin/mcp_config.json` — tokens belong in the gitignored `.devin/mcp_config.local.json`.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/windsurf-workflow.md` — the Windsurf-to-Devin-Desktop transition, Devin Local modes, rules/skills/MCP file map (new and legacy paths), permissions and sandboxing, worktrees and the Agent Command Center, migration from Cascade.
