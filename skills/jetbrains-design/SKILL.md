---
name: jetbrains-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a JetBrains workflow (Junie agent in JetBrains Air inside WebStorm, PhpStorm, IntelliJ IDEA and the other JetBrains IDEs, plus Junie CLI in the terminal; guidelines in .junie/AGENTS.md or root AGENTS.md, skills in .junie/skills or .agents/skills, Ask/Code/Plan modes, Action Allowlist instead of Brave mode, MCP in .junie/mcp/mcp.json, AI Assistant for in-editor help). Use when the user asks to design, redesign or improve a website or landing page in a JetBrains IDE or with Junie, or asks for a JetBrains design workflow."
license: MIT
compatibility: Agent Skills standard — works in JetBrains IDEs via Junie in JetBrains Air (.junie/skills or .agents/skills project, ~/.junie/skills or ~/.agents/skills global) and Junie CLI, plus Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills), Zed (.agents/skills), Devin Desktop (.devin/skills or .agents/skills), AntiGravity (.agents/skills) and other agents that read SKILL.md.
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); JetBrains workflow verified 2026-12-13 — Junie moved into JetBrains Air (standalone Junie plugin off in 2026.3, stopped on 2026.2 on 2026-12-03; .junie/ files carry over), Air in IDEs from 2026.3 with ACP agents (Junie, Claude Agent, Codex, Copilot and others), AI Assistant still a separate plugin until early 2027, Junie skills in .junie/skills + .agents/skills (project and user scope, /skills to manage, /<skill-name> to invoke), guidelines order .junie/AGENTS.md then root AGENTS.md (+ .junie/playbook.md and .junie/rules/*.md) then legacy .junie/guidelines.md, MCP in .junie/mcp/mcp.json, Action Allowlist in ~/.junie/allowlist.json, Brave mode Off/Auto/On, Plan mode read-only (junie.jetbrains.com docs, jetbrains.com Air + AI Assistant docs, JetBrains blog Nov 2026)
---

# JetBrains Design

Design a website the way the best sites on the internet do it — inside the IDE where the code already lives. WebStorm for front-end work, PhpStorm for PHP and WordPress, IntelliJ IDEA for Java and full-stack: the page is real HTML, CSS and JavaScript (or real templates) in a real project, the agent edits across files, runs the checks, and every change lands as a diff you review in the IDE's own VCS tooling. The goal is a live, fast, responsive page a visitor can act on, not a pretty mockup.

JetBrains gives you three AI surfaces and they are not the same product. **Junie** is JetBrains' coding agent — since late 2026 it runs in **JetBrains Air** inside the IDE (the standalone Junie plugin retired: off in 2026.3, stopped on 2026.2 on 3 December 2026, with your account, AI plan and `.junie/` files carried into Air) and as **Junie CLI** in any terminal. **Air** is the workspace that hosts Junie and other ACP agents (Claude Agent, Codex, GitHub Copilot, Gemini, Cursor and more). **AI Assistant** is the older in-editor layer — AI Chat, inline completion, next edit suggestions — still supported as a separate plugin until early 2027. This skill is written for Junie (Air or CLI); know which surface a session is running before wondering why a guideline was ignored (see `references/jetbrains-workflow.md`).

## When to use

- The user asks for a website, landing page, or page redesign in WebStorm, PhpStorm, IntelliJ IDEA, PyCharm, GoLand, RubyMine, Rider, CLion or another JetBrains IDE.
- The user wants a design brief kept in `.junie/AGENTS.md` (or root `AGENTS.md`) with a reusable skill beside it.
- The user wants the same design procedure in the IDE and in Junie CLI / CI.
- The user asks to review or improve an existing coded site with Junie.
- The user is migrating from the retired Junie plugin, or from legacy `.junie/guidelines.md`, into Air + skills.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills), not in an IDE.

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

1. **One guidelines file.** Write the brief — one action, audience, register, tokens, never-dos, plus the project's install/lint/test/build commands — into `.junie/AGENTS.md` (Junie's preferred location; if it exists it is used exclusively) or root `AGENTS.md` if the team shares one brief across agents. A root `AGENTS.md` is combined with `.junie/playbook.md` and every `.junie/rules/*.md`; legacy `.junie/guidelines.md` still works but is deprecated — migrate it, do not keep both alive. Junie does not read `CLAUDE.md` or `GEMINI.md` natively, so one canonical `AGENTS.md` is how every agent in Air finds the same brief.
2. **Ask mode to explore.** Where are the tokens, which template renders the hero, what breaks if the nav changes? Ask is read-only, so exploring costs nothing. In Junie CLI, Plan mode (`/plan`, `Shift+Tab`, or `junie --plan`) does the same job and produces a design document before any code is written.
3. **Code mode to build.** Junie breaks the task into a multi-step plan and executes it — one page or one section per task, with content, hierarchy, constraints and reference styles stated. Never ask for a whole site in one vague prompt. Review the plan before it runs; Auto mode picks Ask vs Code for you, which is fine for small tasks and wrong for a redesign.
4. **Attach context, do not paste it.** In Air, attach selections, files, symbols, test results, VCS changes, console output or screenshots to the prompt. A reference screenshot beats a paragraph describing one.
5. **Commit before a risky change.** A redesign or token change gets a Git commit first (the IDE's VCS tooling, or Junie with approval), so a bad direction is one revert away. Parallel Air sessions compare two registers; keep the winner's diff, roll the other back.
6. **Approvals are the guardrail.** By default Junie asks before terminal commands, edits outside the project and MCP tool calls. Allowlist the safe repeat commands (dev server, tests, the contrast script) in the Action Allowlist (`~/.junie/allowlist.json`) instead of switching Brave mode On — Brave On runs every sensitive action without asking, and JetBrains itself recommends the allowlist over it. Brave Auto is the middle setting: a safety check auto-approves commands it judges safe.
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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section as semantic HTML (`<header>`, `<section>`, `<footer>`) inside a container (max-width 1200–1280px) so the layout holds at every breakpoint. In PhpStorm/WordPress work the same order becomes template parts; in WebStorm/React it becomes components — the order does not change with the stack.

### 5. Layout — tokens first, then flexbox and grid

The site is code, so write it like code — and let the IDE's inspections catch what the eye misses (unused CSS, missing alt text, invalid nesting show up as warnings before the browser does):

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
- **Variables:** hold colours in CSS custom properties; classes use variables, never hard-coded values. The IDE's colour picker and gutter swatches make token edits visual — use them on the variable, not on each usage.
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — run `python3 scripts/check-contrast.py "#111111" "#fafafa"` in the IDE terminal or let Junie run it (allowlist it once); it checks the same pairs the visitor will see live.
- **Never:** flat rainbow linear gradients, pure #000 on pure #fff for long body text (use #111 on #fafafa or similar), or more than one accent colour fighting the CTA.

### 8. Components — one component, every state

- **Components, not copies:** build a component once (nav, button, card, footer) and reuse it everywhere. Editing the component updates every instance. Keep variant axes orthogonal — type, size, state. The IDE's refactorings (extract component/partial, rename symbol across the project) are how a copy-pasted section becomes a component safely.
- **Variants:** alternate appearances of one component — a button with Primary, Secondary and Outline variants; a card with Default and Featured; a nav with Desktop and Mobile.
- **Hover and press states:** every primary CTA gets a hover state (fill flood, scale 1.02, or arrow slide) and a press state.
- **Naming:** purpose-based — `btn-primary`, `card-service` — never `btn-blue` or `big-card`.
- **Buttons:** one primary style (solid accent, white text, 12–16px padding, 8px radius unless the register says sharp), one ghost/secondary. The primary button appears once per section at most.
- **Cards:** quiet borders or soft shadow — pick one, never both. Same radius, same padding, same image ratio across all cards.
- **Images:** real photography or real product shots beat stock. Every image gets an `alt` text that says what is in it. One image ratio per section.
- **Social proof:** a face, a name, a company, one sentence. Anonymous quotes with no source are decoration, not proof.
- **Forms:** ask for the fewest fields that complete the job. Every extra field costs conversions.
- **Dependencies counted:** reach for a library or framework only when plain CSS/JS genuinely cannot do it, and keep dependencies named in `package.json` / `composer.json`, where the IDE already tracks them.

### 9. Motion — one effect per scroll, and it must earn its place

Motion in code is CSS transitions and animations, plus IntersectionObserver or a small animation library for scroll effects.

- **Triggers:** page load, scroll into view, click, hover, pointer move, scroll position. Pick the trigger that matches the moment, not the flashiest one.
- **Rules:** one motion idea per section, never three. Hero: one entrance (fade + slight rise, 0.6–0.8s). Scroll: stagger cards by 60–90ms, never all at once. The CTA never animates in late — it must be visible the moment the section appears.
- **Tailor to breakpoints:** a hover effect that works on desktop does nothing on a phone, so give touch users the same information without the hover.
- **Respect motion:** honour `prefers-reduced-motion` in CSS; the page must still read with motion off.
- **Never:** parallax on body text, infinite loops on the hero, or an animation that delays the one action.

### 10. Content that repeats becomes data, not copy-paste

If the same kind of content appears more than twice (blog posts, team members, services, case studies, products), it is data, not copy-pasted sections:

- **One source of truth:** hold the items in one data file (JSON, a database table, or a CMS collection if the site has one) and render them from one template. In a JetBrains IDE the data file, the template and the query sit in one project — keep them that way.
- **Fields first:** define the fields (title, image, date, link, excerpt) before adding items.
- **Slugs:** every item gets a readable URL slug.
- **Check three real items:** add three real items, render the list and the single-item page, and check both before calling the structure done.

### 11. Responsive + accessibility + publish — never call it done from the IDE alone

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet.
- **Check three widths:** 390px, 768px, 1440px — in a real browser, not only in the IDE preview. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping. Run the dev server from the IDE's run configurations (saved per project, shared with the team) and open it in a real browser; Junie can start it too once the command is allowlisted.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair, and clear the IDE's own accessibility inspections instead of suppressing them.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Staging first:** look at it on a real phone and a real desktop. Review the final diff in the IDE's VCS tool window (or ask Junie for a self-review) before committing; generate the commit message from the diff, then read it before accepting it.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## JetBrains notes

- **The IDE is the workshop, not the design:** Air holds the agent sessions, the diffs, the terminal and the Git history in one window. Build the site in real files, never as pasted text in chat, and review each session's diff before accepting it.
- **Junie lives in Air now:** the standalone Junie plugin retired in late 2026 (off in 2026.3; stopped on 2026.2 on 3 December 2026). Junie runs in JetBrains Air inside the IDE (from 2026.3), as a standalone Air app, in Junie CLI, and in GitHub/GitLab CI. Your `.junie/` files, account and AI plan carry over — if a teammate says "Junie disappeared", they need Air, not a reinstall of the old plugin. AI Assistant remains a separate plugin until early 2027; do not confuse its AI Chat with a Junie session.
- **Install the skill where Junie looks:** project skills live at `.junie/skills/jetbrains-design/` (Junie-specific) or `.agents/skills/jetbrains-design/` (shared with every agent in Air — Claude Agent, Codex, Copilot pick the same folder up); global skills at `~/.junie/skills/` or `~/.agents/skills/` (`%USERPROFILE%\.junie\skills\` on Windows). Junie selects skills automatically by description; `/skills` lists and enables/disables them, and an enabled skill is also invocable as `/jetbrains-design`. Project scope wins on a name collision. If the project already has `.cursor/skills/`, `.claude/skills/` or `.codex/skills/`, Junie CLI detects them and suggests importing into `.junie/skills/` — prefer one shared `.agents/skills/` copy over three drifting ones.
- **Guidelines are constraints, skills are procedures:** guidelines load into every task, so keep them short — brief, tokens, never-dos, commands. This step-by-step procedure lives in the skill and loads only when needed. Know the lookup order: custom path (Settings | Tools | Junie | Project Settings, IDE) → `.junie/AGENTS.md` (used exclusively if present) → root `AGENTS.md` combined with `.junie/playbook.md` and `.junie/rules/*.md` → legacy `.junie/guidelines.md` / `.junie/guidelines/`. Global guidelines live in `~/.junie/AGENTS.md`; project guidelines win on conflict. A stray `.junie/AGENTS.md` silently replaces the team brief in root `AGENTS.md` — keep exactly one.
- **Modes and approvals are guardrails:** Ask explores read-only, Code builds with a plan, Plan mode (CLI) writes the design document first, Auto chooses for you. The Action Allowlist (`~/.junie/allowlist.json`: `fileEditing`, `executables`, `mcpTools`, `readOutsideProject`, `readSecretFile` rules with `prefix`/`pattern` and `allow`/`ask`) is enforced; a line in `AGENTS.md` is weighed by the model. Put non-negotiables in the allowlist, guidance in guidelines. Keep Brave mode Off or Auto for design work; Brave On is for throwaway sandboxes (Junie CLI also has an OS-level sandbox mode on macOS/Linux).
- **Other agents in Air bring their own world:** Claude Agent, Codex, Copilot, Gemini, Cursor and other ACP agents run with their own sign-in, billing and instruction files — Junie settings do not configure them. One canonical root `AGENTS.md` plus shared `.agents/skills/` means every agent finds the same brief and the same design procedure.
- **MCP lives in `.junie/mcp/mcp.json`:** project scope at `.junie/mcp/mcp.json` (committable — keep secrets out; Junie does not support security tokens in MCP configs), user scope at `~/.junie/mcp/mcp.json`, shared between Air and Junie CLI (`/mcp` in the CLI). A component or design-system lookup server belongs here; name the habit in guidelines — "Before writing UI, look up the component" — so the agent actually calls it.
- **AI Assistant for the small stuff, Junie for the section:** inline completion and next edit suggestions refine values while you type; in-editor generation handles a single rule or block; a Junie session handles anything multi-file. Eco mode (plan with the selected model, delegate edits to a cheaper one) and Junie Lite (free baseline tier with a JetBrains account, through 31 December 2026) keep routine design passes cheap; spend frontier models on register and hierarchy decisions.
- **Parallel sessions compare design directions:** run Editorial vs Cinematic as two Air sessions, look at both in the browser, accept the winner's diff and roll the other back.
- **Invoke:** Junie picks this skill up from its description when the user asks for JetBrains/Junie design work, or run `/jetbrains-design` explicitly. Install the folder at `<project>/.junie/skills/jetbrains-design/` or `<project>/.agents/skills/jetbrains-design/` — or install it straight from GitHub with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/jetbrains-design/` into place.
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
- Do not keep two guidelines files alive — `.junie/AGENTS.md` used exclusively means a root `AGENTS.md` beside it is dead text that looks alive; legacy `.junie/guidelines.md` is deprecated, migrate it.
- Do not turn Brave mode On to stop approval prompts — allowlist the specific safe commands instead.
- Do not commit secrets to project `.junie/mcp/mcp.json` — it is committable by design and Junie has no token support in MCP configs; user-scope config stays in `~/.junie/`.
- Do not assume Junie settings configure another agent in Air — Claude Agent and Codex keep their own sign-in, billing and instruction files.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/jetbrains-workflow.md` — the three AI surfaces (Junie in Air, Junie CLI, AI Assistant), the Junie plugin retirement, guidelines lookup order, skills locations, modes and approvals, MCP, models (Eco, Lite), and the file map.
