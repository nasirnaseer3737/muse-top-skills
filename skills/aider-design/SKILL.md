---
name: aider-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with an Aider workflow (open-source terminal pair programmer: no native Agent Skills, AGENTS.md or MCP, so this SKILL.md loads read-only via --read or .aider.conf.yml beside CONVENTIONS.md; ask, code and architect chat modes; explicit /add and /read-only file scoping over a tree-sitter repo map; auto-commits with /diff and /undo; lint and test loops; watch-files AI comments; images, /web and voice). Use when the user asks to design, redesign or improve a website or landing page in Aider, or asks for an Aider design workflow."
license: MIT
compatibility: "Agent Skills standard — in Aider itself there is no skills folder, so load this file read-only (aider --read path/to/aider-design/SKILL.md, or list it under read: in .aider.conf.yml); the same folder also works natively in Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills), OpenCode (.opencode/skills or .agents/skills), Zed (.agents/skills), JetBrains Junie (.junie/skills or .agents/skills) and other agents that read SKILL.md."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Aider workflow verified 2026-12-15 — open-source Apache-2.0 terminal pair programmer (Aider-AI/aider, aider.chat), works with almost any LLM including local models, tree-sitter repo map of the whole codebase, automatic git commits with sensible messages, IDE watch-files AI comments, images and web pages in chat, voice-to-code, automatic lint and test after changes, chat modes code/ask/architect/help, conventions loaded explicitly with --read or read: in .aider.conf.yml, and no documented native Agent Skills, AGENTS.md auto-read or MCP support, so this skill is loaded as a read-only conventions file in Aider and natively elsewhere (aider.chat homepage and docs: commands, conventions, watch, lint-test, images-urls, options, aider_conf; harness surveys checked 2026-12-15)"
---

# Aider Design

Design a website the way the best sites on the internet do it — pairing in the terminal, one committed change at a time. Aider is an open-source (Apache-2.0) AI pair programmer: it runs inside your git repository, edits real files on disk, and commits every change with a sensible message, so any step can be diffed or undone with ordinary git. It connects to almost any LLM, including local models, and builds a map of the whole codebase so it can work in larger projects without reading every file. The page you design is real HTML, CSS and JavaScript; the goal is a live, fast, responsive page a visitor can act on, not a pretty mockup pasted into chat.

One fact shapes everything else: **Aider does not implement the Agent Skills standard.** There is no skills folder it scans, it does not auto-read `AGENTS.md`, and its docs describe no MCP client. Its customisation surface is a conventions file you load explicitly. So in Aider this `SKILL.md` is loaded read-only, exactly like `CONVENTIONS.md`:

```bash
aider --read path/to/aider-design/SKILL.md --read CONVENTIONS.md index.html styles.css
```

or permanently, in `.aider.conf.yml` at the repo root:

```yaml
read:
  - CONVENTIONS.md
  - path/to/aider-design/SKILL.md
```

The same folder still installs natively in Claude Code, Cursor, Codex, OpenCode and other agents that read `SKILL.md` — one procedure, two loading mechanisms. Do not pretend Aider discovered it by description; if it was not loaded with `--read`, it is not in the chat.

## When to use

- The user asks for a website, landing page, or page redesign while pairing in Aider.
- The user wants design rules kept in `CONVENTIONS.md` and loaded read-only every session.
- The user wants the architect/editor split for a design decision: a strong model plans the layout, a cheaper editor model applies the edits.
- The user wants each design step as its own git commit, reviewed with `/diff` and reversible with `/undo`.
- The user is designing from their editor with `--watch-files` AI comments, or feeding Aider a screenshot with `/add` or `/paste`.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills), not a terminal pair programmer.
- The user expects Aider to auto-discover skills, rules or MCP servers — it does not; load files explicitly or pick a tool that does.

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

1. **Clean git tree first.** Aider commits its own edits automatically; your uncommitted work mixed into the same files makes `/diff` and `/undo` ambiguous. Commit or stash your work, then start Aider. Every design step after that is one commit you can inspect or revert.
2. **Two read-only files, two jobs.** `CONVENTIONS.md` holds the project brief Aider cannot infer: one action, audience, register, tokens, never-dos, plus install/dev/test/build commands. This `SKILL.md` holds the procedure. Load both with `--read` or `read:` in `.aider.conf.yml` — read-only files are visible in full but never edited, which is exactly right for rules. Keep `CONVENTIONS.md` short; it rides along on every message.
3. **Scope files explicitly.** Aider separates whole-repo awareness (the repo map) from files it may edit. `/add` only the files this step changes — usually the page template and its stylesheet. `/read-only` reference material (a design-token file, an existing component to match). `/drop` files when a step ends; `/ls` shows what is in the chat, `/tokens` what it costs. A lean chat edits more precisely than a bloated one.
4. **Ask before code, architect for hard calls.** `/ask` discusses without editing — use it to agree the section plan and find where tokens live. Default `code` mode edits. `/architect` splits the turn: the main model reasons and describes the solution in prose, an editor model (`--editor-model`) turns it into exact file edits — worth the second call for register, hierarchy and layout decisions, wasteful for spacing tweaks. Prefixing one message (`/ask ...`) applies to that message only; `/chat-mode ask` makes it stick; `--architect` or `--chat-mode` set it at launch.
5. **Wire the checks once.** `--auto-lint` is on by default; set `--lint-cmd` per language if the project has a real linter or formatter. Set `--test-cmd` and `--auto-test` when a test suite exists, so failures come back into the chat for Aider to fix. For design work the contrast script is the minimum check (step 7).
6. **Pick models by role.** `--model` is the brain, `--editor-model` the hands in architect mode, `--weak-model` writes commit messages and summaries so the flagship model never burns tokens naming a commit. Spend the strong model on decisions; a cheaper or local model is fine for mechanical passes.
7. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. Aider is fast at layout; it does not know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. In Aider, feed a reference with `/web <url>` (scraped to markdown in the chat) or `/add` a screenshot — a vision-capable model reading the actual page beats a paragraph describing it.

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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section as semantic HTML (`<header>`, `<section>`, `<footer>`) inside a container (max-width 1200–1280px) so the layout holds at every breakpoint. One section per Aider turn: each lands as its own commit, so a weak section is one `/undo`, not surgery.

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
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — run `python3 scripts/check-contrast.py "#111111" "#fafafa"`, or from inside the chat `/run python3 scripts/check-contrast.py "#111111" "#fafafa"` so the output is shared. It checks the same pairs the visitor will see live.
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
- **Check three widths:** 390px, 768px, 1440px — in a real browser. Aider's own `--browser` GUI is a chat surface, not a preview of your page; the terminal does not count either. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Staging first:** look at it on a real phone and a real desktop. Review the final commits (`/diff` in chat, `git log` outside it) before pushing; read each commit message before accepting the step.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Aider notes

- **The terminal is the workshop, not the design:** chat, diffs and commits live in Aider; the design lives in real files and is judged in a browser. Build in files, never as pasted text in chat, and review each commit before building on it.
- **No skills, no AGENTS.md, no MCP — load explicitly:** Aider's docs describe no Agent Skills support, no automatic instruction file and no MCP client. `CONVENTIONS.md` and this `SKILL.md` enter the chat only via `--read`, `/read-only`, or `read:` in `.aider.conf.yml`. If a session feels like it forgot the rules, check `/ls` — the file probably was never loaded. The same skill folder installs natively in other agents; do not maintain a second, drifting copy for Aider.
- **Brief is constraints, skill is procedure:** `CONVENTIONS.md` is short and always loaded — brief, tokens, never-dos, commands. This step-by-step procedure is the longer read-only file loaded for design sessions. Both are weighed by the model, not enforced; the enforcement is lint, tests and your review of each commit.
- **Config that persists:** `.aider.conf.yml` loads from home, then repo root, then current directory — last loaded wins; `--config` loads only one file. Put `read:`, `model:`, `lint-cmd:`, `test-cmd:` and `auto-test:` there once instead of retyping flags. API keys belong in `.env` or environment variables, never committed to the repo config.
- **Repo map is awareness, /add is permission:** the tree-sitter repo map gives the model a ranked summary of classes, functions and signatures across the repo within a token budget (`--map-tokens`, `/map` to inspect). It does not make files editable. Only `/add`ed files change; `/read-only` files inform; everything else is scenery. Scope tightly and the edits stay precise.
- **Modes divide talking from changing:** `code` edits (default), `ask` discusses without touching files, `architect` plans with a strong model and edits with `--editor-model`, `help` answers questions about Aider itself. One-message prefixes (`/ask ...`) for a single question; `/chat-mode` to switch persistently. Agree the design in `ask`, spend `architect` on the hard layout call, build in `code`.
- **Git is the safety net:** every edit is auto-committed with a message from the weak model. `/diff` shows changes since your last message, `/undo` reverts the last Aider commit, `/commit` commits edits you made outside the chat, `/git ...` runs raw git. One section per turn keeps each commit reviewable and each mistake one `/undo` away. Turn auto-commits off only if you will commit by hand just as often.
- **Edit formats are model-matched:** Aider asks each model for edits in the format it handles best — SEARCH/REPLACE blocks (`diff`), whole-file (`whole`), unified diff (`udiff`). Leave the default unless edits keep failing to apply; then check `--edit-format` before blaming the prompt. Small files forgive `whole`; large stylesheets need `diff`.
- **Lint and test loops close the circle:** built-in linters run after changes (`--auto-lint`, on by default), custom ones via `--lint-cmd "css: <cmd>"`; `/lint` runs on demand. `/test <cmd>` shares failures with the chat; `--test-cmd` plus `--auto-test` runs the suite after every edit. A formatter wrapped as a lint command keeps generated CSS in house style.
- **Watch-files for editor-driven tweaks:** `aider --watch-files` watches the repo for one-line comments starting or ending with `AI`, `AI!` (do it) or `AI?` (answer it) in your IDE. Good for "tighten this hero spacing AI!" beside the exact rule; keep the terminal chat for section-level work.
- **Images, web and voice are inputs, not magic:** `/add screenshot.png` or `/paste` gives a vision model the actual layout; `/web <url>` scrapes a reference page to markdown; `/voice` transcribes spoken instructions. A screenshot of the broken mobile hero beats three sentences describing it.
- **Headless for checks, interactive for judgment:** `--message` / `--message-file` run one prompt and exit — right for a contrast or SEO audit pass in a script, wrong for choosing a register. There is no JSON output mode; parse the commits and files, not the chat text.
- **Invoke:** in Aider, load it explicitly — `aider --read path/to/aider-design/SKILL.md` — or list it under `read:` in `.aider.conf.yml` so every design session starts with it. Elsewhere, install the folder at `<project>/.agents/skills/aider-design/` or the matching native path — or install it straight from GitHub with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/aider-design/` into place.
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
- Do not assume Aider loaded this skill, `CONVENTIONS.md` or `AGENTS.md` on its own — it loads only what `--read`, `/read-only` or `read:` names; check `/ls`.
- Do not start design work on a dirty git tree — auto-commits will tangle your work with Aider's and `/undo` stops being safe.
- Do not `/add` the whole repo to be safe — bloated context edits worse and costs more; add the files this step changes, read-only the rest.
- Do not commit API keys to `.aider.conf.yml` or the repo — keys belong in `.env` or environment variables.
- Do not claim MCP tools, subagents or skill auto-discovery in Aider — its docs describe none of them; use `/web`, `/run` and explicit file loading instead.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/aider-workflow.md` — loading this skill without native skills support, `CONVENTIONS.md` and `.aider.conf.yml`, chat modes, file scoping and the repo map, auto-commits, edit formats, lint/test loops, watch-files, images/web/voice, headless runs, and the file map.
