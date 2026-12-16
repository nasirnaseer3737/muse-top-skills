---
name: cline-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Cline workflow (open-source agent in VS Code, JetBrains, CLI and desktop — Plan mode to agree the design, Act mode to build it, per-step approval with auto-approve categories and YOLO warnings, shadow-git checkpoints with Compare and Restore, skills in .cline/skills, always-on rules in .clinerules, workflows, @-mentions, MCP servers and browser checks). Use when the user asks to design, redesign or improve a website or landing page in Cline, or asks for a Cline design workflow."
license: MIT
compatibility: "Agent Skills standard — Cline reads .cline/skills (recommended), .clinerules/skills and .claude/skills in a workspace and ~/.cline/skills globally; the same folder also works in Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills), OpenCode (.opencode/skills or .agents/skills), Zed (.agents/skills), JetBrains Junie (.junie/skills or .agents/skills) and other agents that read SKILL.md."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Cline workflow verified 2026-12-16 — open-source Apache-2.0 agent across VS Code and forks, JetBrains, terminal CLI (npm i -g cline), desktop and SDK on one core; Plan mode reads and discusses without editing, Act mode edits and runs commands, different models per mode, per-step approval in the IDE with auto-approve categories and YOLO mode, CLI prompt runs auto-approve by default, shadow-git checkpoints after each tool use with Compare and three Restore options, skills with progressive loading in .cline/skills, .clinerules/skills and .claude/skills plus ~/.cline/skills, rules in .clinerules or .cline/rules with AGENTS.md, .cursorrules and .windsurfrules also read, workflows, @-mentions, MCP servers and Memory Bank (docs.cline.bot skills, auto-approve, checkpoints, IDE, CLI reference and TUI pages; 2026 Cline guides checked 2026-12-16)"
---

# Cline Design

Design a website the way the best sites on the internet do it — plan first, approve each step, and keep every change reversible. Cline is an open-source (Apache-2.0) AI coding agent that runs where you already work: a VS Code extension (also in Cursor, Windsurf, VSCodium and Antigravity), a JetBrains plugin, a terminal CLI and a desktop app, all on one agent core. It reads your workspace, edits real files, runs terminal commands, watches linter and compiler errors, and can call MCP tools. You bring the model — Anthropic, OpenAI, Google, OpenRouter, Bedrock, Vertex, or a local model via Ollama or LM Studio. The page you design is real HTML, CSS and JavaScript; the goal is a live, fast, responsive page a visitor can act on, not a pretty mockup pasted into chat.

Two ideas shape everything else. First, **Plan and Act are separate modes**: in Plan mode Cline reads files, searches and discusses strategy but cannot modify anything; switch to Act and it executes the agreed plan, keeping the whole planning conversation. Second, **nothing happens without approval by default in the IDE** — every file edit and terminal command is shown and waits — and every step leaves a checkpoint you can compare or restore. Design work suits that rhythm: agree the register and section plan where nothing can break, then build one section at a time where every diff is reviewable and every mistake is one restore away.

Install this skill where Cline looks for it:

```text
<workspace>/.cline/skills/cline-design/SKILL.md   (recommended, project)
~/.cline/skills/cline-design/SKILL.md             (global, all projects)
```

Cline also scans `.clinerules/skills/` and `.claude/skills/` in the workspace. Skills load progressively: only the name and description (~100 tokens) sit in context at startup, the body loads when a request matches the description (or you invoke `/cline-design`), and bundled references load only when needed. Manage skills from the Skills tab — the scale icon at the bottom of the Cline panel, left of the model selector — where each skill has an enable/disable toggle. If the skill never triggers, check the toggle and that the folder name matches `name` exactly before blaming the prompt.

## When to use

- The user asks for a website, landing page, or page redesign while working in Cline (IDE, CLI or desktop).
- The user wants the design agreed in Plan mode before any file changes, then built in Act mode.
- The user wants design rules always on in `.clinerules/` and this procedure loaded only for design tasks.
- The user wants per-step approval, checkpoints and rollback while an agent restyles a real project.
- The user wants a repeatable design pass saved as a workflow, or design context kept across sessions in a Memory Bank.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills), not an editor agent.
- The user wants inline autocomplete or single-line edits — that is the editor's completion, not a Cline task.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — 4 questions, answered from the request

Before touching a file, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. Plan in Plan mode, build in Act mode

1. **Start every design task in Plan mode.** Ask Cline to read the relevant templates, stylesheets and tokens and propose: the register, the section order, which files it will touch, and how it will verify. Plan mode cannot edit or run commands, so the discussion is safe. Push back here — correcting a plan costs a sentence, correcting a built page costs a restore.
2. **Rules are always on; the skill is on demand.** Put the short, permanent constraints in `.clinerules/` (or `.cline/rules/`), one topic per file — tokens, never-dos, commands — and commit them so collaborators get the same behaviour. Cline also reads `AGENTS.md`, `.cursorrules` and `.windsurfrules`, so rules written for other tools carry over. This skill holds the longer procedure and loads only for design work. Toggle individual rules off in the Rules panel when prototyping needs an exception, instead of deleting them.
3. **Mention context, do not paste it.** Use `@` mentions for the files, folders and problems that matter — the token file, the component to match, the screenshot of the broken mobile hero. Precise context edits precisely; a whole-repo dump edits vaguely and costs more.
4. **Different models per mode.** Turn on "Use different models for Plan and Act": a stronger reasoning model plans register, hierarchy and layout; a faster, cheaper model applies the edits. Spend intelligence on decisions, not on spacing tweaks.
5. **Approve deliberately.** In the IDE, every edit and command waits for approval. Read the diff before approving — approval is the design review. Auto-approve only categories you trust: start with "Read project files", add edits only with checkpoints on, and leave commands, browser and MCP manual until a specific reason appears. **YOLO mode auto-approves everything, including destructive commands and Plan-to-Act transitions — never for design work on a real project.** Note the CLI flips the default: prompt runs auto-approve unless you pass `--auto-approve false`, so scripted design passes need that flag and a clean tree.
6. **Checkpoints are the safety net.** After each tool use Cline snapshots the workspace into a shadow Git repository, separate from your real history, including untracked files. **Compare** shows exactly what a step changed; **Restore** offers Restore Files (keep the conversation), Restore Task Only (keep the code), or Restore Files & Task (start over from a known good state). One section per Act turn keeps each checkpoint meaningful.
7. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. Cline is fast at layout; it does not know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. Feed Cline the actual reference — an image in the chat or an `@` mention — because a vision-capable model reading the real page beats a paragraph describing it.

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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section as semantic HTML (`<header>`, `<section>`, `<footer>`) inside a container (max-width 1200–1280px) so the layout holds at every breakpoint. Agree this order in Plan mode; build one section per Act turn so each checkpoint is one reviewable section.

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
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — ask Cline to run `python3 scripts/check-contrast.py "#111111" "#fafafa"` as a terminal command in Act mode and approve it, so the result lands in the task. It checks the same pairs the visitor will see live.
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
- **Check three widths:** 390px, 768px, 1440px — in a real browser. Cline's browser tool can fetch and inspect pages, and Live Server refreshes as files change, but neither replaces looking at the page yourself. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Staging first:** look at it on a real phone and a real desktop. Review the final checkpoints with Compare before committing; checkpoints are not Git and do not replace a real commit.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Cline notes

- **The panel is the workshop, not the design:** plans, diffs and approvals live in Cline; the design lives in real files and is judged in a browser. Build in files, never as pasted text in chat, and read each diff before approving it.
- **Plan is free, Act is accountable:** Plan mode reads, searches and argues without touching anything — spend it on register, section order and file scope. Act mode keeps the planning conversation and executes; if the plan was vague, Act will improvise. The loop is Plan, push back, Act, verify.
- **Rules, skills, workflows — three different jobs:** rules in `.clinerules/` load on every task (short constraints, committed); skills in `.cline/skills/` load when the description matches (longer procedures, progressive disclosure); workflows are saved prompt sequences you invoke by name for a repeatable pass, such as a responsive check. Do not stuff a procedure into rules — it taxes every task — and do not expect a skill to enforce a token; that is a rule plus your approval.
- **Approval categories are a dial, not a switch:** read project files, read all files, edit project files, execute safe commands, use the browser, use MCP servers — each auto-approves separately, evaluated per tool call. Safe commands are the model's judgement (`requires_approval` flag), not a fixed allowlist, so keep command approval manual on anything that matters. YOLO mode removes every check; the CLI's prompt mode auto-approves by default, so `--auto-approve false` is the safe scripted setting.
- **Checkpoints beat fear:** shadow-git snapshots after each tool use, untracked files included, your real Git history untouched. Compare before you restore; Restore Files keeps the conversation, Restore Task Only keeps the code, Restore Files & Task rewinds both. Editing an earlier message with "Restore All" rewinds files to that point and resubmits — the clean way to change direction mid-design. Checkpoints make cautious auto-approve practical; they do not make YOLO wise.
- **Context hygiene keeps quality up:** `@` mentions for exact files, `/newtask` to start fresh with a distilled summary when a task gets long, `/smol` (or `/compact` in the TUI) to compress history, `/deep-planning` when a redesign needs investigation before a plan. A bloated context designs worse and costs more on every turn.
- **Memory Bank for long projects:** Cline does not remember past sessions by itself. The documented Memory Bank pattern keeps Markdown files in `memory-bank/` — brief, product context, active context, system patterns, tech context, progress — read at the start of each task via a rule. Worth it for a multi-week redesign; overkill for a landing page. Say "update memory bank" and it reviews all files.
- **MCP adds tools, name them in the prompt:** connect servers from the MCP Servers icon (Configure tab) in the IDE, or `cline mcp` in the CLI; config lives in `~/.cline/data/settings/cline_mcp_settings.json`. A design-system or docs server, a browser server, a database of real content — each becomes a tool Cline can call, still behind approval unless you auto-approve MCP. Browse the MCP Marketplace before hand-writing JSON.
- **Surfaces share one core:** VS Code and forks, JetBrains, CLI (`npm i -g cline`, Node 20+, 22 recommended), desktop and the `@cline/sdk` share rules, skills, MCP and provider settings. In the TUI, Tab toggles Plan/Act and Shift+Tab toggles auto-approve all — know which state you are in before pressing enter. Headless CLI runs suit audits (contrast, SEO, link checks) with `--json` output; register and hierarchy still need a human in the loop.
- **Invoke:** ask Cline to design a page and the skill triggers by description, or type `/cline-design`. Elsewhere, install the folder at `<project>/.agents/skills/cline-design/` or the matching native path — or install it straight from GitHub with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/cline-design/` into place.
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
- Do not skip Plan mode on a redesign and let Act improvise the register — agree the design where nothing can break.
- Do not enable YOLO mode, or run the CLI with default auto-approve, on a real project — every check disappears, including destructive commands.
- Do not approve diffs unread to keep momentum — approval is the design review, and checkpoints only help if you notice the problem.
- Do not put API keys in `.clinerules/`, skills or any committed file — provider keys belong in Cline's settings, never in the repo.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/cline-workflow.md` — Plan and Act modes, approval categories and YOLO, checkpoints and restore options, rules vs skills vs workflows, `@` mentions, Memory Bank, MCP, CLI/TUI notes, and the file map.
