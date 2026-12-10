---
name: codex-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Codex CLI workflow (OpenAI's terminal agent — AGENTS.md project memory, skills in .agents/skills, $codex-design invocation, sandbox and approval modes, codex exec headless runs, MCP servers in config.toml, /review and /init). Use when the user asks to design, redesign or improve a website or landing page in Codex, or asks for a Codex design workflow, a terminal-based site build, or a code-first site from the command line."
license: MIT
compatibility: Agent Skills standard — works in Codex (.agents/skills, ~/.agents/skills, or .codex/skills), Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), AntiGravity (.agents/skills), Gemini CLI (.gemini/skills or .agents/skills) and other agents that read SKILL.md.
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); OpenAI "Build skills for ChatGPT and Codex" docs at learn.chatgpt.com (skill discovery, $ invocation, /skills, $skill-creator, $skill-installer, progressive disclosure, agents/openai.yaml, plugins vs skills) + Codex CLI flags and sandbox docs (openai/codex, docs.arantic.com, cubic.dev), verified 2026-12-10
---

# Codex Design

Design a website the way the best sites on the internet do it — from the terminal, with Codex. The design IS the code: real HTML, CSS and JavaScript files in a real project folder, written and edited by a terminal agent that reads the whole codebase, runs the build and the checks itself, and keeps its memory in `AGENTS.md`. The goal is not a pretty mockup, it is a live, fast, responsive site a visitor can act on the moment it ships.

> **Codex is two things at once.** The **Codex CLI** (`codex`) is OpenAI's open-source terminal agent; the **Codex IDE extension** and the **ChatGPT desktop app** run the same skills. This skill is written for the CLI, and everything here transfers to the IDE extension — the same `AGENTS.md`, the same skill folders, the same `~/.codex/config.toml`.

## When to use

- The user asks for a website, landing page, or page redesign in Codex.
- The user asks for a website built as code — HTML/CSS/JS files in a project folder — from the terminal.
- The user asks for a Codex design workflow, an `AGENTS.md` design system, a reusable skill, or a headless scripted build.
- The user asks to review or improve an existing coded site.
- The user asks for motion, scroll effects, or interactions implemented in code.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — then the design belongs in Figma, Framer or Webflow (see the matching skills), not in the terminal.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — 4 questions, answered from the request

Before touching a file, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. Start from a project folder — never from a vague prompt

A terminal build starts from a directory with a memory file, not from a one-line wish (see `references/codex-workflow.md`):

1. **One bounded build** — `cd` into the project, run `codex`, and give it one page or one section at a time with clear content, hierarchy, constraints and reference styles. Never ask for a whole site in one vague prompt. The agent scaffolds the first draft from a brief — then you refine it, prompt by prompt.
2. **Write the brief into memory** — put the one action, the audience, the register and the design tokens in `AGENTS.md` (run `/init` first, then edit what it generated). Every session then starts from the same rules, and the agent stops re-asking.
3. **Refine in the terminal** — adjust the CSS, components and interactions with short follow-up prompts until it feels like yours. Every agent change is a visible diff you review; nothing the agent makes is locked.
4. **Trust the folder before a risky change** — a redesign or a design-system change gets a Git commit first, so `git revert` can roll it back. The live site never carries an unreviewed experiment.
5. **Keep judgment human** — register, hierarchy, copy and the one action are yours. The agent is fast at layout; it is not good at deciding what the page is for.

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

### 5. Layout — the box model, classes, flexbox and grid

The site is code, so write it like code (see `references/codex-workflow.md`):

- **Classes first:** style with classes, never with inline styles on single elements. A class named `btn-primary` reused everywhere beats ten one-off buttons. Modifier classes (`.btn-primary.large`) carry only the differences.
- **Box model:** every element is content → padding → border → margin, with `box-sizing: border-box` globally. Set widths in relative units where they should flex (%, rem, vw) and pixels where they must not.
- **Flexbox for flow:** nav links, card rows, form fields, a hero's headline + line + button. Set direction, gap, alignment and wrap on the parent, never nudge children with pixel offsets.
- **Grid for repeated content:** service cards, portfolio index, pricing row — shared tracks, gaps and minimum column widths on the parent. One deliberate grid break per page, not five.
- **Custom properties for tokens:** hold colours, type sizes and spacing in CSS custom properties (`--color-accent`, `--space-4`) on `:root`, so one change updates the whole site. Classes use the variables, never hard-coded values.
- **Spacing:** one base unit, 4px or 8px, and never deviate. Section padding 80–120px desktop, 48–64px mobile.
- **Hierarchy:** one dominant element per screen. The eye must land on the headline first, the CTA second, everything else after.
- **Scannable:** short paragraphs (2–3 lines), real subheads, bullets for lists. Nobody reads a wall of text; everybody scans it.

### 6. Typography — type does the work

Typography is the single biggest differentiator between a good page and a great one.

- **Families:** at most two — one display face for headings, one for body/UI. One neo-grotesk (Inter, Neue Montreal, Suisse, Sora, Manrope) can carry almost everything; add ONE contrasting voice only if the register earns it: a high-contrast serif for editorial, or a mono for data/labels.
- **Scale:** pick a ratio and keep it — 1.25, 1.333, 1.5 or 1.618. Example scale (8px base): display 96–160px hero, H1 64–80px, H2 40–48px, H3 24–32px, body 16–18px, small/labels 12–14px.
- **Classes for type:** every size in the scale is a class (`.h1`, `.body-lg`) bound to type variables, so a size change is one edit, not a hundred.
- **Display type:** large and confident — hero headlines 64px and up on desktop, tracking −0.02em to −0.05em, line-height 0.85–1.05.
- **Body text:** line-height 1.5–1.7, max 65–75 characters per line. Never set body text below 16px.
- **Labels:** small caps or mono at 11–13px for eyebrows, nav, captions — the "small and confident" UI text that award sites use in the corners.
- **Never:** more than two families, all-caps body text, letter-spacing tweaks without a deliberate reason, or a system font for display headings.

### 7. Colour — commit, don't decorate

- **Rule:** 60% dominant (usually a neutral — white, off-white, near-black), 30% secondary, 10% one accent. One accent colour, used for the CTA and nothing else that competes with it.
- **Source of colour:** monochrome plus imagery is a complete palette. Or commit to ONE bold field colour (a deep red, an acid green) and let everything else stay quiet. Half-committed colour — pale gradients everywhere — reads as generic AI output.
- **Variables:** hold colours, typography and spacing in CSS custom properties so one change updates the whole site. Classes use variables, never hard-coded values.
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify with the script before calling the design done — run it from inside Codex with `python3 scripts/check-contrast.py "#111111" "#fafafa"` — it checks the same pairs the visitor will see live.
- **Never:** flat rainbow linear gradients, pure #000 on pure #fff for long body text (use #111 on #fafafa or similar), or more than one accent colour fighting the CTA.

### 8. Components — one component, every state

- **Components, not copies:** build a component once (nav, button, card, footer) and reuse it everywhere — a snippet, a partial, or a component in the project's framework. Editing the component updates every instance. A component with thirty variants is a maintenance bomb; keep the axes orthogonal — type, size, state.
- **Variants:** alternate appearances of one component — a button with Primary, Secondary and Outline variants; a card with Default and Featured; a nav with Desktop and Mobile. Keep the primary variant the most-used state, not the fanciest.
- **Hover and press states:** every primary CTA gets a hover state (fill flood, scale 1.02, or arrow slide) and a press state. A button that does nothing on hover feels dead.
- **Naming:** purpose-based — `btn-primary`, `card-service` — never `btn-blue` or `big-card`.
- **Buttons:** one primary style (solid accent, white text, 12–16px padding, 8px radius unless the register says sharp), one ghost/secondary. The primary button appears once per section at most.
- **Cards:** quiet borders or soft shadow — pick one, never both. Same radius, same padding, same image ratio across all cards.
- **Images:** real photography or real product shots beat stock. Every image gets an `alt` text that says what is in it. One image ratio per section.
- **Social proof:** a face, a name, a company, one sentence. Anonymous quotes with no source are decoration, not proof.
- **Forms:** ask for the fewest fields that complete the job. Every extra field costs conversions.
- **Custom code last is wrong here:** in Codex the code IS the product — but reach for a library or framework only when plain CSS/JS genuinely cannot do it, and keep dependencies counted and named.

### 9. Motion — one effect per scroll, and it must earn its place

Motion in code is CSS transitions and animations, plus IntersectionObserver or a small animation library for scroll effects — no builder panel hides it (see `references/codex-workflow.md`).

- **Triggers:** page load, scroll into view, click, hover, pointer move, scroll position. Pick the trigger that matches the moment, not the flashiest one.
- **Rules:** one motion idea per section, never three. Hero: one entrance (fade + slight rise, 0.6–0.8s). Scroll: stagger cards by 60–90ms, never all at once. The CTA never animates in late — it must be visible the moment the section appears.
- **Tailor to breakpoints:** a hover effect that works on desktop does nothing on a phone, so give touch users the same information without the hover.
- **Respect motion:** keep every effect subtle enough that the page still reads with motion off, and honour `prefers-reduced-motion` in CSS. A visitor who disables motion must still get the whole page.
- **Never:** parallax on body text, infinite loops on the hero, or an animation that delays the one action.

### 10. Content that repeats becomes data, not copy-paste

If the same kind of content appears more than twice (blog posts, team members, services, case studies, products), it is data, not copy-pasted sections:

- **One source of truth:** hold the items in one data file (JSON, or a CMS collection if the site has one) and render them from one template. A new item then looks right with no extra design work.
- **Fields first:** define the fields (title, image, date, link, excerpt) before adding items, or the first ten items will each have a different shape.
- **Slugs:** every item gets a readable URL slug.
- **Check three real items:** add three real items, render the list and the single-item page, and check both before calling the structure done.

### 11. Responsive + accessibility + publish — never call it done from the terminal alone

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means the base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet. Never copy another tool's numbers blindly — in code, the direction is yours to choose, so choose once.
- **Check three widths:** 390px, 768px, 1440px — in a real browser, not only in the terminal. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping. Serve the folder (`python3 -m http.server 8000` or the project's own dev server) and open it in a real browser.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes. Fill the fields in, do not leave the defaults.
- **Staging first:** serve the site locally or on a staging URL and look at it on a real phone and a real desktop. Every publish is a Git commit — the site keeps its history, and a branch lets a redesign merge back only when approved.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Codex notes

- **The terminal is the workshop, not the design:** Codex holds the agent, the shell, the file tools and the Git history in one window. Build the site in real files (HTML, CSS, JS), never as pasted text in chat.
- **Install the skill where Codex looks:** repository skills live at `.agents/skills/codex-design/` (shared with the team through Git — Codex scans `.agents/skills` from the folder you start in up to the repo root, so a skill in a subfolder serves that service and one at the root serves everyone); personal skills at `~/.agents/skills/`; machine-wide at `/etc/codex/skills/`. The older `.codex/skills/` path also works. The same folder works in Claude Code, Cursor, AntiGravity and Gemini CLI — link it into each tool's skills folder.
- **Invoke it two ways:** type `$codex-design` in a prompt, or run `/skills` and pick it from the picker — or just ask for the design and let Codex pick it from the description. Only the name, description and path load at first (progressive disclosure); Codex reads the full `SKILL.md` only when it decides the skill fits.
- **AGENTS.md is the always-on memory:** Codex reads `AGENTS.md` before doing any work — a global file in `~/.codex/AGENTS.md`, then one file per folder from the project root down to where you started, joined together, up to 32 KiB by default. Put the rules that apply to every task there (test command, lint step, naming, folders never to touch) and the design system itself. Put a procedure you only need sometimes in a skill, not in `AGENTS.md` — if `AGENTS.md` keeps growing toward its size limit, move each procedure into its own skill and leave a one-line rule behind.
- **Sandbox and approvals are two separate dials:** the sandbox decides what a command *can* do (`read-only`, `workspace-write`, `danger-full-access` — enforced by Seatbelt on macOS, Landlock/seccomp on Linux, a native sandbox on Windows); the approval policy decides when Codex must *ask* (`on-request`, `never`). Everyday work in a Git repo is Auto: `codex --sandbox workspace-write --ask-for-approval on-request`. Network access is off by default — a build that needs the network asks first. Never use `--dangerously-bypass-approvals-and-sandbox` (`--yolo`) on a live project; it removes the boundary approvals depend on.
- **Headless mode scripts the build:** `codex exec "build the hero section from docs/brief.md"` runs one task without the interactive UI and returns the result — the way to put a design pass into a script or CI. `codex exec` starts read-only; add `--sandbox workspace-write` when it must write files, `--ask-for-approval never` when it must never ask, and `-m <model>` to pick the model. `codex resume` reopens the last session; `codex review` reviews a branch or a pull request.
- **Slash commands that matter for design work:** `/init` (generate an `AGENTS.md` scaffold), `/review` (review the current changes), `/model` (switch model mid-session), `/skills` (list and pick skills), `/mcp` (list configured MCP servers), `/diff` (show what changed), `/permissions` (set what Codex may do without asking), `/compact` (summarise a long conversation so the build can continue). Type `$` to see the skills you can mention.
- **MCP connects the outside world:** configure servers in `~/.codex/config.toml` under `[mcp_servers.<name>]` (the CLI and the IDE extension both read that one file; restart after editing). A line in `AGENTS.md` — "Before writing UI, look up the component with the shadcn MCP" — makes the lookup the habit for the whole repo. A server in a repo's `.codex/config.toml` only loads once the project is trusted.
- **Skills vs plugins:** a skill is the authoring format for one workflow; a plugin is an installable bundle that can hold several skills plus MCP servers and lifecycle hooks. Use a skill for a reusable design workflow; package it as a plugin only when you want to share it widely or ship it together with a service connection. ChatGPT and Codex share one plugin directory.
- **Optional Codex-only metadata:** `agents/openai.yaml` inside the skill folder controls how the skill looks in the ChatGPT desktop app (display name, brand colour, default prompt), whether Codex may pick it on its own (`policy.allow_implicit_invocation`, true by default — set it to false for a skill with side effects, so it only runs when named), and which MCP tools it depends on. Other agents ignore this file.
- **The skill list has a budget:** by default the starting list uses at most 2% of the model context window, or 8,000 characters when the window size is unknown. With many skills installed, Codex shortens descriptions first and may leave some out with a warning — raise it in `~/.codex/config.toml` with `[skills] max_context_tokens = 10000` (the cap), or turn off skills you do not use with `[[skills.config]] path = "..." enabled = false`.
- **Create the next skill the same way:** type `$skill-creator` and describe the task, or make a folder with a `SKILL.md` by hand — name and description in the frontmatter, imperative steps, no script unless the same input must always give the same output. `$skill-installer` adds curated skills from OpenAI's openai/skills repo (GitHub CI repair, PDF, Linear). Read a skill before installing it, the way you would read a script.
- **Invoke:** the agent picks this skill up from its description when the user asks for Codex design work. Install the folder at `<project>/.agents/skills/codex-design/` or `~/.agents/skills/codex-design/` — or install it straight from GitHub with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/codex-design/` into place.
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
- Do not run the agent with `--yolo` / `--dangerously-bypass-approvals-and-sandbox` on a live project — approvals exist so a bad edit cannot ship itself.
- Do not put a step-by-step procedure in `AGENTS.md` when a skill will do — `AGENTS.md` is for always-on rules; a skill is for a job you only need sometimes.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/codex-workflow.md` — Codex workflow, Agent Skills discovery and frontmatter rules, AGENTS.md memory, sandbox and approval modes, codex exec headless runs, MCP servers in config.toml, skills vs plugins, agents/openai.yaml, and the skill-list context budget.
