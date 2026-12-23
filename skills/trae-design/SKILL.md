---
name: trae-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a TRAE workflow (ByteDance agent-first IDE: Agent window for parallel and cloud tasks, IDE window with IDE mode and SOLO mode, built-in Agent and custom agents, rules in .trae/rules with AGENTS.md and CLAUDE.md compatibility, skills in .trae/skills, MCP servers, CUE completion, sandbox and Privacy mode, dollar usage balance). Use when the user asks to design, redesign or improve a website or landing page in TRAE, or asks for a TRAE design rule, agent or SOLO build."
license: MIT
compatibility: "Agent Skills standard — TRAE reads this folder natively at .trae/skills/trae-design in a project or ~/.trae/skills globally; the same folder works in Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills) and other agents that read SKILL.md."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); TRAE workflow verified 2026-12-23 — ByteDance development app merged from TraeWork and TraeCode into one TRAE with Agent and IDE windows across desktop, web and mobile, IDE mode and SOLO mode inside the IDE window, built-in Agent (Builder and Builder with MCP merged May 2026) plus custom agents with own prompt, MCP servers and toolsets, project rules in .trae/rules and global rules in ~/.trae/user_rules with AGENTS.md import and CLAUDE.md / CLAUDE.local.md compatibility, native skills in .trae/skills and ~/.trae/skills loaded on demand by description, MCP from marketplace or manual JSON, CUE completion, sandbox with ~/.trae/sandbox.json, opt-in Privacy mode, plans Free / Pro $20 / Pro+ $60 / Ultra $200 billed as a dollar usage balance with no Claude model in the built-in list (custom model via own key, OpenAI Chat Completions or Anthropic Messages format) (docs.trae.ai and 2026 guides reading the official docs and pricing checked 2026-12-23)"
---

# TRAE Design

Design a website the way the best sites on the internet do it — inside ByteDance's agent-first development app. TRAE is not only an editor: the desktop app splits into an **Agent window** (several agent tasks at once, across projects, handed to the cloud, pull requests reviewed) and an **IDE window** (editor with VS Code extensions, terminal, debugging, source control, remote SSH/WSL). Web and mobile clients share the same tasks, so a build started at a desk can be checked from a phone. Inside the IDE window sit two modes: **IDE mode**, where you read each diff and decide, and **SOLO mode**, where you describe the requirement in text or voice and the AI leads — plan, code generation, testing, preview, change summary.

**Pick the window by who holds the steering wheel.** Design judgement — register, hierarchy, the one action — is decided in IDE mode, one section per turn, diffs read as they land. SOLO mode and cloud tasks earn their keep on work whose result can be checked mechanically: a page built to an already-agreed brief with tests, a mechanical restyle across many files, a second variant built in parallel while you review the first. A SOLO summary at the end is not a design review; the page still gets looked at in a browser before it ships.

**Loading this skill in TRAE.** TRAE supports skills defined in a `SKILL.md` file natively. Put the folder at `.trae/skills/trae-design/` in the project or `~/.trae/skills/` globally. The agent scans the short descriptions of every skill first and loads the full text only when a task matches, which keeps context — and the usage balance — for the work itself. The Marketplace also installs skills; a skill installed from there and this folder follow the same format, so the same folder works in Claude Code, Cursor and Codex.

## When to use

- The user asks for a website, landing page, or page redesign while working in TRAE (desktop, web or mobile).
- The user wants a design brief handed to SOLO mode or a cloud task, with guardrails that keep it on-register.
- The user wants design rules in `.trae/rules/` so every task and window designs the same way.
- The user wants a custom design agent with its own prompt, MCP servers and toolset.
- A project already carries `AGENTS.md` or `CLAUDE.md` instructions and design work moves into TRAE without rewriting them.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills).
- The change is a one-line tweak — dispatching a cloud task for a button colour burns balance; edit it in IDE mode.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — four answers before any window opens

Before touching a file, pin down four things, and write them where the agent will read them (step 2), not only in chat:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions. A SOLO or cloud task gets the same four answers verbatim in its requirement text — an agent running unattended cannot ask what the page is for.

### 2. Set the bounds before the build — rules, agent, model, sandbox, privacy

1. **Rules are always-on design law — keep them short.** Project rules live in `.trae/rules/` as Markdown; global rules live in `~/.trae/user_rules` (macOS/Linux) or `%userprofile%/.trae/user_rules` (Windows). Rules are loaded in full when a chat starts and occupy context continuously, unlike skills, which load on demand — so a rule file holds only what must always apply: token names, type scale, breakpoint direction, the one-accent rule, "never lorem ipsum", the brief's one action and register. The design procedure stays in this skill. TRAE also reads cross-tool instruction files: `AGENTS.md` placed in the project root (enable **Include AGENTS.md in the context** under Settings > Rules & Memories) and `CLAUDE.md` / `CLAUDE.local.md`, which are imported when a project migrates from Claude Code. One source of truth: if the team already keeps instructions in `AGENTS.md`, design law goes there and `.trae/rules/` stays thin — two rule sets that disagree produce a design that follows neither.
2. **One built-in Agent, custom agents for roles.** The built-in **Agent** (the older Builder and Builder with MCP agents merged into it in May 2026; SOLO Coder became SOLO Agent — tutorials using the old names are stale) handles general design builds. Define a **custom agent** when a role needs its own prompt, MCP servers and toolset: a read-only design reviewer that screenshots and reports but never edits, or a section builder limited to component files. Custom agents can be called by other agents and shared or imported via links. A role boundary in the agent's toolset holds; the same boundary written in a prompt is advice.
3. **Model choice is a budget choice.** TRAE bills a dollar usage balance included in the plan (Free $0 with a one-time allowance and Auto mode only, Pro $20, Pro+ $60, Ultra $200 — check trae.ai/pricing for current figures), spent by tokens processed, so a heavy model drains it faster. The built-in list is multi-vendor (GPT, Gemini, Kimi, GLM, DeepSeek, MiniMax, ByteDance Seed; the list differs for U.S. users) and names no Claude model — Claude arrives as a **custom model** with your own key in Anthropic Messages format (or OpenAI Chat Completions format for compatible services), billed to your provider account, not the TRAE balance. Spend the strong model on register, hierarchy and copy decisions; section builds to an agreed brief and mechanical restyles run fine on a cheaper one. Free-plan usage does not reset monthly — treat it as a trial balance, not an allowance.
4. **Sandbox and auto-run: bounds for unattended work.** Agent commands can run in a sandbox with file-access controls and high-risk command blocking (macOS, Windows including WSL 2, Linux via Remote SSH and bubblewrap), configured per user in `~/.trae/sandbox.json` with `readWrite` / `readOnly` paths and a network policy; read-only wins on overlap, the longer path takes priority, and allowlisted command prefixes bypass the sandbox — keep that list short. SOLO mode, cloud tasks and auto-run settings get the sandbox on, a committed tree, and a brief with numbers in it. Permission approval presets (Manual Approval, Auto Approval via an LLM Guardian, Full Access) decide who confirms operations beyond the sandbox; design work on a client repo starts at Manual.
5. **Privacy mode is opt-in — turn it on before client work.** Without it, chat interactions including code snippets and AI outputs may be used for analytics, product improvement and model training; with it on (Settings > Account > Privacy Mode, only while logged in) they are not. Codebase files are not used for those purposes either way, and codebase indexing uploads temporarily for embeddings then deletes the plaintext — and is being phased out, so do not build a workflow on it. Check the switch on every machine; a team setting verified once is not verified everywhere.
6. **MCP: add tools, not noise.** Agents act as MCP clients; servers come from TRAE's marketplace or manual JSON configuration (`.trae/mcp.json` for the project, enabled under Settings > MCP; stdio servers take `command`/`args`/`env`, HTTP servers take `url`/`headers`). Skills describe how a task is done, MCP servers provide the tools — a browser server limited to navigate and screenshot beats forty tools in every context. Reference secrets through environment variables, never literal keys in a committed config.
7. **CUE is for typing speed, not design decisions.** CUE covers completion, chained and multi-line edits, next-edit prediction, smart imports and renaming (docs name Python, TypeScript and Go). Accept its edits in component code freely; never let a completion choose a colour, a size or a section order — those come from the tokens and the brief.
8. **One section per turn in IDE mode; parallel tasks for variants.** Build hero, check it, then proof, then services — diff read before the next section starts. The Agent window's parallel and cloud tasks (plan caps of 2/10/15/20 concurrent) fit variant exploration: two registers built side by side from the same brief, compared in the browser, loser deleted. Parallel tasks editing the same files collide; variants live in separate folders or branches.
9. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. Windows, modes and cloud tasks move work around; they do not know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. Name the category and the borrowed mechanisms in the task requirement or the design rule file, so a SOLO run and the next session inherit the choice instead of re-rolling it. Give the agent a screenshot of the current page and the exact files in scope — precise context spends less balance than a vague prompt retried three times.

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

- **Custom properties for tokens:** colours, type sizes and spacing live in CSS custom properties (`--color-accent`, `--space-4`) on `:root`, named in the design rule file so every window and task reuses them. One edit updates the whole site; hard-coded values are how designs drift.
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
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — run `python3 scripts/check-contrast.py "#111111" "#fafafa"` for every text/background pair.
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
- **Check three real items:** add three real items, render the list and the single-item page, and check both before marking the task complete.

### 11. Responsive + accessibility + publish — never call it done from a summary alone

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet. Record the direction in the rules so no window or task flips it.
- **Check three widths:** 390px, 768px, 1440px — in a real browser. A SOLO preview, a cloud-task summary or a browser MCP screenshot does not replace looking at the page yourself. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Review the diff, not the summary:** walk the change summary from a SOLO or cloud task against the actual files and the built page; a claim in a summary is a lead to check, not a result. Then commit rules, skill and code together.
- **Staging first:** look at it on a real phone and a real desktop — the mobile client checking task status is not the same as the page rendering on a phone browser. Commit before any SOLO or cloud run you cannot afford to lose.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## TRAE notes

- **Window, mode, rule, skill, agent, MCP — six different jobs.** The Agent window runs parallel and cloud tasks; the IDE window edits and debugs. IDE mode keeps you deciding per diff; SOLO mode hands the lead to the AI. A rule in `.trae/rules/` is always-on law loaded in full; a skill is a procedure loaded when its description matches: this file. A custom agent packages a role with its own prompt, MCP servers and toolset. MCP servers provide tools; skills describe how to use them. Putting this procedure in a rule taxes every chat; putting always-on law only in a skill means it applies only when the skill loads.
- **The balance is the meter — spend it on judgement.** Usage is a dollar balance spent by tokens, refreshed per period on paid plans, one-time on Free, with no pay-as-you-go top-up on the pricing page; a custom model on your own key is the way past an empty balance. Strong model for brief, register and review; cheap model or Auto for mechanical builds. Precise context (exact files, a screenshot, numbers in the brief) is a cost control, not just a quality one.
- **Know which TRAE your guide describes.** Current: one TRAE merged from TraeWork and TraeCode (October 2026), Agent + IDE windows, desktop/web/mobile, built-in Agent, skills in `.trae/skills/`, dollar usage balance. Older guides describe a free VS Code-style IDE with unlimited models, Builder / Builder with MCP agents, SOLO Coder, or TraeWork/TraeCode as separate apps — superseded. The open-source `bytedance/trae-agent` CLI is a separate MIT research agent, not the app, and unlocks none of its plans or models. TRAE ships changes often; treat version, model and price details in any guide as a dated snapshot and check docs.trae.ai.
- **Region changes the model list.** U.S. users see a shorter built-in table than non-U.S. users; a workflow written around a model your region does not list fails at the picker. Custom models with your own key are region-independent.
- **Install:** download TRAE for macOS, Windows or Linux from trae.ai (web and mobile clients need no desktop install), sign in, turn on Privacy mode, optionally import VS Code extensions and settings. Copy this folder to `<project>/.trae/skills/trae-design/` (or `~/.trae/skills/`), or clone the collection with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/trae-design/` into place. Start a fresh chat so discovery picks it up, then ask for a design.
- **One file first:** for multi-file work, build one file/section first and verify it before the rest.

## Do not

- Do not copy another site's layout, colours, fonts or copy as seen — take the mechanism, restyle it.
- Do not use lorem ipsum or placeholder copy in a delivered design; write real, short copy or say what copy is still needed.
- Do not use placeholder text as a substitute for real content in rules, briefs or task requirements either — an unattended agent ships what it was given.
- Do not add a section, colour, font or animation because it looks impressive — every element must serve the one action.
- Do not ship a site you have not looked at in a real browser at mobile width.
- Do not build components with hard-coded values — every visual property binds to a CSS custom property, or the site will drift.
- Do not ship a half-built content structure — define fields, add three real items, check the list and single-item page, then publish.
- Do not use a library or framework for something plain CSS and a few lines of JavaScript already do — it hides behaviour and adds weight.
- Do not mix mobile-first and desktop-first breakpoints in one stylesheet — pick one direction and keep it.
- Do not hand SOLO mode or a cloud task a brief without the one action, register and numbers — unattended agents cannot ask what the page is for.
- Do not treat a SOLO or cloud-task summary as verification — read the diff and look at the page.
- Do not stuff this procedure into `.trae/rules/` — rules load in full every chat; the skill loads on match.
- Do not keep two disagreeing instruction sets — pick `AGENTS.md`, `CLAUDE.md` or `.trae/rules/` as the source of truth and keep the others thin.
- Do not run unattended tasks without the sandbox on and a committed tree, or allowlist command prefixes you would not run yourself.
- Do not start client work before Privacy mode is on and checked on that machine.
- Do not put literal secrets in `.trae/mcp.json` or a custom-model config committed to the repo — reference environment variables and keep values out of git.
- Do not assume a model in a guide exists in your region's built-in list — check the picker, or bring your own key.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/trae-workflow.md` — windows and modes, rules and cross-tool instruction files, skills and the Marketplace, built-in and custom agents, models and the usage balance, MCP configuration, CUE, sandbox and permission approval, Privacy mode, cloud tasks and clients, and the migration table from older TRAE guides.
