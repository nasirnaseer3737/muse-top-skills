---
name: goose-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a goose workflow (open-source local agent from Block, now Agentic AI Foundation; desktop app, CLI and API; any model provider or local model; AGENTS.md and .goosehints context files; skills in .agents/skills; MCP extensions; permission modes; YAML recipes you can run, share and schedule; headless goose run). Use when the user asks to design, redesign or improve a website or landing page in goose, or asks for a goose design workflow or recipe."
license: MIT
compatibility: "Agent Skills standard — goose reads this folder natively at .agents/skills/goose-design in a project or ~/.agents/skills on one machine (also .goose/skills, .claude/skills and ~/.claude/skills for backward compatibility); the same folder works in Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills), Amp (.agents/skills) and other agents that read SKILL.md."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); goose workflow verified 2026-12-21 — open-source Apache-2.0 Rust agent founded by Block, donated 2026-04-07 to the Agentic AI Foundation at the Linux Foundation alongside MCP and AGENTS.md, repo aaif-goose/goose and docs at goose-docs.ai, desktop app plus CLI plus API, 15+ model providers plus local Ollama models plus ACP providers wrapping Claude Code or ChatGPT subscriptions, context files AGENTS.md and .goosehints loaded from working directory to repo root with nested files and global ~/.config/goose/.goosehints, CONTEXT_FILE_NAMES to add CLAUDE.md, native skills in .agents/skills and ~/.agents/skills plus plugin skills with .goose/skills and .claude/skills backward compatibility, /skills loading and goose skills list, MCP extensions in ~/.config/goose/config.yaml with Developer and Computer Controller built in, four permission modes with autonomous as the documented default and subagents only in autonomous mode, YAML recipes with title/description/instructions or prompt plus parameters/extensions/settings/sub_recipes, goose run headless and goose schedule cron recipes, goose review (goose-docs.ai skills page and 2026 guides following the official docs checked 2026-12-21)"
---

# Goose Design

Design a website the way the best sites on the internet do it — with an agent that runs on your own machine and answers to no single model vendor. goose is an open-source (Apache 2.0, Rust) general-purpose agent: desktop app, CLI and API. Block founded it and donated it on 7 April 2026 to the Agentic AI Foundation (AAIF) at the Linux Foundation, alongside Anthropic's MCP and OpenAI's AGENTS.md — which is why goose speaks both natively. Code lives at `aaif-goose/goose`, docs at goose-docs.ai; old `block/goose` links redirect.

**Local first, model your choice.** goose runs where your files are and connects to 15+ providers (Anthropic, OpenAI, Google, Azure, Bedrock, OpenRouter and more), to a local model through Ollama for no per-token cost, or through ACP providers that wrap an existing Claude Code or ChatGPT subscription. Pick the model per job: a strong reasoning model for the design brief and layout, a cheaper or local one for repetitive section builds. Switch inside a session with `/model`, or `/model --provider <name>`.

**Loading this skill in goose.** goose reads the Agent Skills standard natively through its built-in skills platform extension (enabled by default; newer builds call the loader Summon). Recommended locations: `.agents/skills/` in a project, `~/.agents/skills/` globally, plus skills from installed plugins under `~/.agents/plugins/<plugin-name>/`. For backward compatibility goose also finds `.goose/skills/`, `.claude/skills/` and `~/.claude/skills/` — the shared `.agents/skills/` folder is the one to commit, because Codex, Cursor, Amp and others read it too. At session start goose adds each skill's name and description to its instructions and loads the full body when your request matches, when you ask for it by name, or when you load it directly in the CLI with `/skills goose-design`. Verify discovery with `goose skills list`. Note `npx skills add … -a goose` targets `.goose/skills/` (project) and `~/.config/goose/skills/` (global) — both still read, but confirm with `goose skills list` after installing that way.

## When to use

- The user asks for a website, landing page, or page redesign while working in goose (desktop or CLI).
- The design work must stay on the user's machine, use a local model, or switch providers per job.
- The user wants design rules committed as `AGENTS.md` / `.goosehints` so every session designs the same way.
- The user wants the design pass packaged as a recipe — rerun it on the next client site, in CI, or on a schedule.
- The user wants a scripted, headless design audit (`goose run -t …`).

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills).
- The user has no model provider, subscription or local model goose can reach — set that up first (`goose configure`), then design.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — 4 questions, answered from the request

Before touching a file, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions. Agree the brief in Chat Only mode (`/mode chat`) before any file changes — it costs nothing and prevents a confident build in the wrong direction.

### 2. Set the bounds before the build — mode, context files, extensions

1. **Permission mode first: autonomous is the default, and that is a trap on a repo you care about.** goose has four modes: Completely Autonomous (`/mode auto` — modifies and deletes files and uses extensions without approval), Smart Approval (`/mode smart_approve` — auto-approves low-risk actions, flags the rest), Manual Approval (`/mode approve` — asks before any tool), Chat Only (`/mode chat` — no tools, no file changes). The docs warn autonomous is applied by default. For design work on a real client repo, start in Smart Approval; use Manual Approval for the first session in an unfamiliar codebase; reserve Autonomous for a disposable checkout or a recipe you have already watched succeed. Set the default under Settings → Chat → Default Mode (desktop) or `goose configure` → goose settings → goose mode (CLI). Subagents — parallel helpers goose spins up itself — only run in autonomous mode, so a parallel section build is an autonomous-mode decision, not a free extra.
2. **Context files are always-on design law — keep them short.** By default goose looks for both `AGENTS.md` and `.goosehints` at each level, from the working directory up to the repository root, picking up nested ones as it works in subfolders; a global `~/.config/goose/.goosehints` applies to every session and local hints win on conflict. Hints need the Developer extension enabled. Put only what must always apply in these files: token names, type scale, breakpoint direction, the one-accent rule, "never lorem ipsum". The design procedure stays in this skill, loaded on match — stuffing it into `.goosehints` taxes every request. An `@README.md`-style reference inside a hints file pulls that file in immediately; a plain mention points goose at a file to read when needed, which is the cheaper way to reference a long design doc. To reuse another agent's file, set `CONTEXT_FILE_NAMES='["AGENTS.md", "CLAUDE.md", ".goosehints"]'`.
3. **Extensions are MCP servers — enable the few the job needs.** Every goose extension connects over MCP; 70+ are documented. Built-ins that matter for design: **Developer** (file edits and shell — on by default, and hints depend on it) and **Computer Controller** (web scraping, file caching, browser/desktop automation — the visual-check route). Add extensions in the desktop Extensions sidebar, via `goose configure` → Add Extension, or for one session with `--with-builtin developer`, `--with-extension "npx -y some-mcp-server"` or `--with-streamable-http-extension <url>`. Persistent config lives under the `extensions` key in `~/.config/goose/config.yaml` (Windows: `%APPDATA%\Block\goose\config\config.yaml`); supported types are `builtin`, `platform`, `stdio` and `streamable_http` — old SSE entries must migrate to `streamable_http`. Any MCP server you already use with another agent should work here; a browser server limited to navigate/screenshot beats forty tools in every context. goose scans external extension packages for known malware before starting them — still, only add servers you can name a source for.
4. **Sessions are resumable — name them per client.** `goose session` starts in the project; `goose session -n <name>` names it, `goose session -r` resumes the last one, Ctrl+C exits. One named session per design job keeps brief, screenshots and diffs together. ACP providers (subscription wrapping) cannot resume or fork sessions yet — if you need resumable design sessions, use a direct provider or local model.
5. **One section per message, diff reviewed before the next.** goose will happily rebuild the whole page in one turn. Ask for one section, read the diff, then ask for the next — and commit between sections, because Git, not goose, is the checkpoint you can trust.
6. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. Modes, models and extensions move work around; they do not know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. Show goose a screenshot of the current page (desktop app accepts images; Computer Controller can fetch the live page) — a vision-capable model reading the page beats a paragraph describing it.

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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section as semantic HTML (`<header>`, `<section>`, `<footer>`) inside a container (max-width 1200–1280px) so the layout holds at every breakpoint. Agree this order before the first edit; build one section per message.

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
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — have goose run `python3 scripts/check-contrast.py "#111111" "#fafafa"` through the Developer extension and keep the output in the session, or paste the result yourself.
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

### 11. Responsive + accessibility + publish — never call it done from the session alone

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet.
- **Check three widths:** 390px, 768px, 1440px — in a real browser. Computer Controller or a browser MCP extension can navigate and screenshot, but it does not replace looking at the page yourself. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Review the diff like code:** `goose review` checks the working tree against `HEAD` (or a range such as `main...HEAD`), can discover extra checks from `.agents/checks/*.md` and scoped instructions from `.agents/REVIEW.md`, and runs checks in parallel — `--dry-run` previews the prompt, `--severity low` shows every finding. Put design checks (contrast pairs, breakpoint direction, one-accent rule) in `.agents/checks/` so every design diff gets them.
- **Staging first:** look at it on a real phone and a real desktop. Commit before any autonomous-mode run you cannot afford to lose.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Goose notes

- **Skill, hints, recipe — three different jobs.** A skill is a procedure loaded when the description matches: this file. `AGENTS.md` / `.goosehints` are always-on law every session obeys: short constraints, committed. A recipe is a packaged, shareable run: instructions or prompt, parameters, extensions and model settings in one YAML (or JSON) file — `title` and `description` required, plus at least one of `instructions` or `prompt`; `parameters`, `extensions`, `settings` and `sub_recipes` optional. Package a proven design pass as a recipe (`goose recipe validate design-pass.yaml`, then `goose run --recipe design-pass.yaml --params client=…`, `--interactive` to steer it, `--render-recipe` to preview, `--output-format json` for scripts) and schedule a recurring audit with `goose schedule add --schedule-id weekly-design-audit --cron "0 0 9 * * 1" --recipe-source ./recipes/design-audit.yaml`. Slash commands can map to recipes in config, which is how a team gets a `/design-pass` command. A recipe that has never been watched succeeding does not get autonomous mode or a schedule.
- **Headless is for audits, not taste.** `goose run -t "your prompt"` runs one prompt and exits; `goose run -i plan.md` reads instructions from a file. A scripted contrast/responsive/SEO audit fits headless; open-ended design judgement belongs in an interactive session where you can see screenshots and diffs.
- **Know which goose your guide describes.** Current: AAIF/Linux Foundation governance, `aaif-goose/goose`, goose-docs.ai, skills in `.agents/skills/` with Summon loading, `streamable_http` extensions, recipes + schedule + review. Older guides describe `block/goose`, block.github.io docs, `.goose/skills/`-only discovery, the deprecated Skills extension (v1.16–v1.24, replaced by Summon in v1.25+), and SSE extensions — all superseded, all still readable for backward compatibility where noted.
- **Local does not mean free or private by itself.** The agent runs on your machine, but prompts go to whichever provider you configured — a cloud provider sees your code; a local Ollama model does not. API keys live in `~/.config/goose/config.yaml` and your provider account; never put keys in `.goosehints`, `AGENTS.md`, recipes you share, or prompts. Check which provider a session is on (`/model`) before pasting client material into it.
- **Install:** desktop app for macOS/Linux/Windows (macOS: `brew install --cask block-goose`), CLI via `curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh | bash` (add `CONFIGURE=false` to skip interactive setup; macOS `brew install block-goose-cli`; Windows PowerShell script), update with `goose update`, configure provider and extensions with `goose configure`. Then copy this folder to `<project>/.agents/skills/goose-design/` (or `~/.agents/skills/`), or clone the collection with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/goose-design/` into place. Confirm with `goose skills list`, then start a fresh session so discovery picks it up.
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
- Do not start design work in autonomous mode on a repo you care about — it is the default, so switch to Smart or Manual Approval first and commit before any autonomous run.
- Do not stuff this procedure into `.goosehints` — hints are sent every request; the skill loads on match.
- Do not schedule or share a recipe you have not watched succeed interactively first.
- Do not put provider API keys in context files, shared recipes or prompts — config.yaml and the provider account are their home.
- Do not assume a session is private because goose is local — check the configured provider first.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/goose-workflow.md` — AAIF move and old-link redirects, install and providers (incl. ACP limits), permission modes and subagent gating, context-file loading order, skill discovery locations and precedence notes, MCP extension types and config, recipes/schedule/headless/review, and the migration table from older goose guides.
