---
name: zed-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Zed editor workflow (Agent Panel threads with @-context, Write/Ask/Minimal agent profiles, AGENTS.md instructions, skills in .agents/skills, MCP context servers, External Agents such as Claude and Codex over ACP, Inline Assistant for single-rule edits, Edit Prediction while typing). Use when the user asks to design, redesign or improve a website or landing page in Zed, or asks for a Zed design workflow."
license: MIT
compatibility: Agent Skills standard — works in Zed (.agents/skills project or ~/.agents/skills global), Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills), Devin Desktop (.devin/skills or .agents/skills), AntiGravity (.agents/skills) and other agents that read SKILL.md.
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Zed workflow verified 2026-12-12 — Agent Panel and profiles, instruction-file precedence (.rules first, AGENTS.md seventh, only first match read), skills in ~/.agents/skills and .agents/skills since v1.4 replaced the Rules Library, MCP under context_servers, External Agents via ACP registry (zed.dev docs, kipt.me and iceberglakehouse.com Zed AI guides, localskills.sh, better-design.com)
---

# Zed Design

Design a website the way the best sites on the internet do it — in a fast editor, with an agent thread beside the code. The page is real HTML, CSS and JavaScript in a real project; the agent reads the worktree, edits across files, runs the checks, and every change arrives as a diff you accept or reject. The goal is a live, fast, responsive page a visitor can act on, not a pretty mockup.

Zed gives you three agent paths and they do not share settings: the native **Zed Agent**, **External Agents** (Claude, Codex, Gemini CLI and others over the Agent Client Protocol), and **Terminal Threads**. This skill works in all three, but know which one a thread is running before wondering why an instruction was ignored (see `references/zed-workflow.md`).

## When to use

- The user asks for a website, landing page, or page redesign in Zed.
- The user wants a design brief kept in `AGENTS.md` with a reusable skill beside it.
- The user wants two design directions compared as parallel Agent Panel threads.
- The user asks to review or improve an existing coded site in Zed.
- The user is moving old Zed Rules Library entries into skills.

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

### 2. Set up the thread before building

1. **One instruction file.** Write the brief — one action, audience, register, tokens, never-dos — into `AGENTS.md` at the repo root. Then check the repo for higher-priority files (`.rules`, `.cursorrules`, `.windsurfrules`, `.clinerules`, `.github/copilot-instructions.md`, `AGENT.md`): Zed reads only the first match, so a stray `.cursorrules` silently replaces your brief. Merge and delete until one file remains.
2. **Ask profile to explore.** Where are the tokens, which component renders the hero, what breaks if the nav changes? Ask is read-only, so exploring costs nothing.
3. **Write profile to build.** One page or one section per prompt, with content, hierarchy, constraints and reference styles stated. Never ask for a whole site in one vague prompt.
4. **Context with `@`.** Mention the token file, the section being rebuilt, the diagnostics to fix. Drag a reference screenshot into the thread instead of describing it. Watch the token count — context you can see is context you control.
5. **Commit before a risky change.** A redesign or token change gets a Git commit first, so a bad direction is one revert away. Parallel threads compare two registers; merge the winner's diff, reject the other.
6. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. The agent is fast at layout; it does not know what the page is for.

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

The site is code, so write it like code:

- **Custom properties for tokens:** colours, type sizes and spacing live in CSS custom properties (`--color-accent`, `--space-4`) on `:root`. One edit updates the whole site; hard-coded values are how designs drift.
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
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — run `python3 scripts/check-contrast.py "#111111" "#fafafa"` in Zed's built-in terminal; it checks the same pairs the visitor will see live.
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
- **Check three widths:** 390px, 768px, 1440px — in a real browser, not only in the editor. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping. Serve the folder from Zed's terminal (`python3 -m http.server 8000` or the project's dev server, saved as a task in `.zed/tasks.json`) and open it in a real browser.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Staging first:** look at it on a real phone and a real desktop. Review the final diff in Zed's Git panel before committing; a shared project lets a teammate follow along live for the design review.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Zed notes

- **The editor is the workshop, not the design:** the Agent Panel holds the threads, the diffs, the terminal and the Git history in one window. Build the site in real files, never as pasted text in chat, and accept each diff change by change.
- **Install the skill where Zed looks:** project skills live at `.agents/skills/zed-design/` (shared with the team through Git, loaded only from trusted worktrees); global skills at `~/.agents/skills/zed-design/`. Run it with `/zed-design` or an `@skill` mention, or let the agent pick it from the description. The same folder works in Claude Code, Cursor, Codex and Devin Desktop — link it into each tool's skills folder.
- **Instructions are constraints, skills are procedures:** `AGENTS.md` loads into every thread, so keep it short — brief, tokens, never-dos. This step-by-step procedure lives in the skill and loads only when needed. Personal always-on instructions go in `~/.config/zed/AGENTS.md`. Remember the precedence trap: only the first of `.rules`, `.cursorrules`, `.windsurfrules`, `.clinerules`, `.github/copilot-instructions.md`, `AGENT.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` is read.
- **Profiles and permissions are guardrails:** Ask explores read-only, Write builds, Minimal answers without tools. `agent.tool_permissions` regex rules always-allow safe commands, always-confirm risky ones (deploy, publish, `sudo`), or block them. A line in `AGENTS.md` is weighed by the model; a permission rule is enforced. Put non-negotiables in permissions, guidance in instructions.
- **External Agents bring their own world:** Claude, Codex, Gemini CLI and others install from the ACP Registry (`zed: acp registry`) and run with their own sign-in, billing and instruction files — Zed Agent settings do not carry over. One canonical `AGENTS.md` means every agent finds the same brief; a Claude thread also reads `CLAUDE.md`, so do not let the two drift apart.
- **MCP is called context servers:** servers sit under `context_servers` in `~/.config/zed/settings.json` (local `command` + `args`, or remote `url`), or Settings → AI → MCP Servers. A component or design-system lookup server belongs here; name the habit in `AGENTS.md` — "Before writing UI, look up the component" — so the agent actually calls it. Never commit tokens to the project's `.zed/settings.json`.
- **Inline Assistant for one rule, Agent Panel for one section:** select a CSS rule and describe the change in place for a spacing or hover tweak; use a thread for anything multi-file. Edit Prediction (Zeta by default, Tab to accept) refines values while you type — it is not a design tool.
- **Parallel threads compare design directions:** run Editorial vs Cinematic as two threads, look at both in the browser, accept the winner's diff and reject the other. The token count per thread keeps the cost of exploring visible.
- **Old Rules Library entries are skills now:** since Zed v1.4, on-demand rules migrated to `~/.agents/skills/` (with `disable-model-invocation: true`) and always-on rules to Instructions. Review what migrated before trusting it, and delete stale copies.
- **Share without a repo:** Copy Share Link in Settings → AI → Skills produces a self-contained `zed://skill` link embedding the whole `SKILL.md` — a teammate installs it in two clicks.
- **Invoke:** the agent picks this skill up from its description when the user asks for Zed design work. Install the folder at `<project>/.agents/skills/zed-design/` or `~/.agents/skills/zed-design/` — or install it straight from GitHub with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/zed-design/` into place.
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
- Do not leave two instruction files in a repo — Zed reads only the first match, so the second is dead text that looks alive.
- Do not assume Zed Agent settings configure an External Agent — Claude and Codex in Zed keep their own sign-in, billing and instruction files.
- Do not commit MCP tokens to `.zed/settings.json` — tokens belong in user settings (`~/.config/zed/settings.json`).

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/zed-workflow.md` — the three agent paths (Zed Agent, External Agents over ACP, Terminal Threads), Agent Panel and profiles, instruction-file precedence, skills since v1.4, MCP context servers, Inline Assistant and Edit Prediction, collaboration and the file map.
