---
name: augment-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with an Augment Code workflow (Context Engine indexing a whole codebase, VS Code and JetBrains Agent and Chat, Auggie CLI, Cosmos cloud agents, rules in .augment/rules with AGENTS.md and CLAUDE.md hierarchy, skills in .augment/skills, MCP servers, toolPermissions, hooks and subagents). Use when the user asks to design, redesign or improve a website or landing page in Augment or Auggie, or asks for an Augment design rule, agent or Cosmos automation."
license: MIT
compatibility: "Agent Skills standard — Augment and Auggie read this folder at .augment/skills/augment-design in a workspace or ~/.augment/skills globally (also .claude/skills and .agents/skills); the same folder works in Claude Code, Cursor, Codex and other agents that read SKILL.md."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Augment workflow verified 2026-12-24 — Context Engine cloud index respecting .gitignore and .augmentignore, VS Code and JetBrains extensions with Agent, Agent Auto and Chat modes plus checkpoints, Auggie CLI 1.x rewrite (npm @augmentcode/auggie, Node 20+, interactive TUI, --print headless, /skill:name invocation, --skill and --no-skills, skills precedence ~/.augment/skills over workspace .augment/skills over .claude/skills and .agents/skills, rules Always/Manual/Auto in .augment/rules with CLI always_apply and agent_requested and Manual IDE-only, hierarchical AGENTS.md and CLAUDE.md, .augment-guidelines, user guidelines 24576 chars and workspace guidelines plus rules 49512 chars, toolPermissions allow/deny/ask-user/webhook-policy/script-policy most-restrictive-wins in settings.json tiers, hooks PreToolUse/PostToolUse and lifecycle events, custom agents and subagents in .augment/agents, MCP mcpServers in settings, Cosmos cloud and self-hosted agents on triggers, dollar usage plans Standard $20 and Business $100 with provider list price plus 40 percent service fee, Harness acquisition of Cosmos, Auggie CLI and Context Engine announced 2026-10-08) (docs.augmentcode.com skills, guidelines, permissions, hooks and settings pages updated 2026-12-14, plus 2026 guides reading the official docs and pricing checked 2026-12-24)"
---

# Augment Design

Design a website the way the best sites on the internet do it — inside Augment Code, whose whole pitch is retrieval: a **Context Engine** indexes the workspace in Augment's cloud so the agent pulls the relevant components, tokens and past pages out of a large codebase instead of guessing. Augment reaches you four ways: **VS Code and JetBrains extensions** (Agent, Agent Auto and Chat in the editor), the **Auggie CLI** in a terminal, **Cosmos** cloud agents that wake on tickets, pull requests and alerts, and the Context Engine itself served over MCP to other agents. Design work uses that retrieval honestly: the index finds your real design system; it does not invent one, and a retrieved component is a lead to read, not proof it fits the brief.

**Pick the surface by who reviews the diff.** Register, hierarchy and the one action are decided with a human reading diffs — Agent mode in the IDE, or Auggie interactively, one section per turn. Agent Auto, `auggie --print` and Cosmos earn their keep on work checkable mechanically: a page built to an agreed brief with tests, a token rename across fifty files the index can find, a variant built while you review the first. An unattended summary is not a design review; the page still gets looked at in a browser before it ships.

**Loading this skill in Augment.** Skills follow the agentskills.io standard. Put the folder at `<workspace>/.augment/skills/augment-design/` to share it with the team, or `~/.augment/skills/` for every workspace — user scope wins over workspace on a name clash, and `.claude/skills/` plus `.agents/skills/` folders are discovered too, searched up to the git root. In Auggie, type `/skill:augment-design` to invoke it directly (text after the command rides along), `--skill <path>` loads a folder for one run, and `--no-skills` turns discovery off while explicit `--skill` folders still load. In the VS Code extension, skills are a public-beta opt-in in Settings (0.789.0 and later) with Auto, Manual and Disabled modes — check the mode before wondering why a design chat ignored the skill. The agent also sees each skill's name and description and loads the full text when a task matches, so a precise description is the trigger.

## When to use

- The user asks for a website, landing page, or page redesign while working in Augment (VS Code, JetBrains, Auggie CLI or Cosmos).
- The codebase is large and the design must reuse existing components and tokens the Context Engine can retrieve.
- The user wants design rules in `.augment/rules/` so every Agent, Chat and Auggie session designs the same way.
- The user wants a Cosmos automation or a headless `auggie --print` design pass with permissions that bound it.
- A project already carries `AGENTS.md` or `CLAUDE.md` instructions and design work moves into Augment without rewriting them.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills).
- The change is a one-line tweak — dispatching a Cosmos agent for a button colour burns usage; edit it in Agent mode.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — four answers before the index is queried

Before touching a file, pin down four things, and write them where the agent will read them (step 2), not only in chat:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions. A Cosmos trigger or a `--print` run gets the same four answers verbatim in its instruction — an agent woken by a ticket cannot ask what the page is for.

### 2. Set the bounds before the build — index, rules, mode, permissions, cost

1. **Index hygiene decides what the agent can see.** Opening a workspace uploads it to Augment's cloud for indexing (usually under a minute, longer on big repos). Everything is indexed except what `.gitignore` and a root `.augmentignore` exclude; `.augmentignore` uses gitignore globs both ways — plain patterns exclude tracked files, a `!` prefix pulls back something `.gitignore` hides. Exclude secrets, generated output and vendored code before the first design chat, and pull back only what design genuinely needs (a tokens package, a component library). If a component "does not exist" to the agent, check the ignore files before concluding anything. Extra repositories and folders can join the workspace context when the design system lives elsewhere.
2. **Rules are always-on design law — keep them short and split by type.** Workspace rules live in `.augment/rules/` (Markdown or `.mdc`), user rules in `~/.augment/rules/` and always apply. Three types: **Always** joins every prompt, **Auto** attaches when its description matches, **Manual** waits for an @-mention in the IDE. The Auggie CLI maps these to `always_apply` and `agent_requested` frontmatter and skips Manual rules entirely — a design rule the CLI must obey is never Manual. Hierarchical `AGENTS.md` and `CLAUDE.md` files in subdirectories load for work under them (walking up to the workspace root), while `.augment/rules/` loads only from the root; the legacy root `.augment-guidelines` file still sets workspace guidelines. One source of truth: tokens, type scale, breakpoint direction, the one-accent rule and the brief go in one Always rule or `AGENTS.md`, section-specific law in Auto rules with sharp descriptions, and this procedure stays in the skill. Budgets are real: user guidelines cap at 24,576 characters, workspace guidelines plus rules at 49,512, applied manual first, then always and auto, then `.augment-guidelines` — a bloated rule set silently loses its tail.
3. **Mode is the approval dial in the IDE.** **Agent** edits files but pauses before terminal commands and external integration calls (run with the play button, or Skip). **Agent Auto** edits, runs commands and calls MCP tools without asking. **Chat** explains and suggests changes you apply one at a time. Design judgement starts in Agent or Chat; Agent Auto only on a committed tree with a brief that has numbers in it. Checkpoints let you roll back a bad section — use them per section, not per day.
4. **Permissions bound the CLI and Cosmos — not the IDE.** `toolPermissions` rules in `settings.json` are honoured by the Auggie CLI and Cosmos cloud agents; the IDE extension does not enforce them, so an IDE session is bounded by mode and your diff review, not by the permission file. Five permission types: `allow`, `deny`, `ask-user` (denied without an interactive UI), `webhook-policy` and `script-policy`. Rules evaluate top-down, first match wins inside one policy, and across policies the most restrictive wins: `deny` over `webhook-policy` over `script-policy` over `ask-user` over `allow` — so a `--permission` deny on the command line always beats a settings allow. Settings tiers run managed (`/etc/augment/settings.json`) over `.augment/settings.local.json` over committed `.augment/settings.json` over `~/.augment/settings.json`; committing the project file is how a team policy (no `git merge`, no deploy commands) reaches every cloud agent. Run `/permissions` in Auggie to see the active rules from every source before an unattended run.
5. **Hooks make checks deterministic.** Hooks in `settings.json` intercept lifecycle events; `PreToolUse` and `PostToolUse` run synchronously and only `PreToolUse` can block a tool call, while `Stop`, `SessionStart`, `SessionEnd`, `PromptSubmit` and `Notification` run in the background. A design guard that must hold — contrast script on token edits, no edits under `dist/` — belongs in a `PreToolUse` hook or a permission deny, not in a rule the model may skim. Hook matchers use the short Auggie 1.x tool names (`read`, `edit`, `write`, `bash`, `grep`, `find`); 0.x names still match for now and `/hooks` flags them.
6. **Subagents and custom agents package roles.** Built-in `general-purpose`, `explore` and `plan` subagents run with their own context, prompt and tools, in parallel, with a progress summary in the main thread; custom agents are Markdown files in `.augment/agents/` or `~/.augment/agents/` (the 1.x replacement for personas — `/persona` is gone). A read-only design reviewer that screenshots and reports, and an `explore` pass that maps existing components before a build, are the two roles design actually needs. A boundary in an agent's tool list holds; the same boundary in a prompt is advice.
7. **MCP: add tools, not noise — and remember Augment is also a server.** Servers are `mcpServers` entries in settings (stdio command or `http`/`sse` URL), added in the IDE through Easy MCP, the Settings panel or Import from JSON, and in the CLI with `auggie mcp add` (`--project` writes the shared `.augment/settings.json`). Not every MCP server works well with Augment's models, and tool definitions eat context until discovery hides them behind `find-tool`/`execute-tool`. One browser server limited to navigate and screenshot beats forty tools. In the other direction, `auggie --mcp` serves the Context Engine's `codebase-retrieval` to other agents — useful when design happens in Claude Code or Cursor but the index lives here. Reference secrets through environment variables, never literal keys in a committed config.
8. **Cost is metered in dollars — spend it on judgement.** Plans carry a dollar usage allowance (Standard $20/month, Business $100/month at the December 2026 check, each up to 50 seats; verify on the pricing page), spent at the model provider's list price plus a 40% service fee on the LLM part, with Cosmos compute billed per hour in small steps and pay-as-you-go top-ups beyond the allowance. Model choice (Claude, GPT, Gemini, Kimi, GLM and others) is therefore a budget choice: strong model for register, hierarchy and copy; cheaper model for section builds to an agreed brief and mechanical restyles. Precise context — exact files, a screenshot, numbers in the brief — is a cost control, because retrieval plus retries is where the allowance goes.
9. **One section per turn with a human; parallel work for variants.** Build hero, check it, then proof, then services — diff read before the next section starts. Subagents, worktrees and Cosmos runs fit variant exploration: two registers built side by side from the same brief, compared in the browser, loser deleted. Parallel agents editing the same files collide; variants live in separate folders, branches or worktrees.
10. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. The index retrieves, the modes approve, Cosmos triggers — none of them know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. Name the category and the borrowed mechanisms in the design rule or the Cosmos instruction, so the next session inherits the choice instead of re-rolling it. Ask the Context Engine what already exists first — the component that matches the mechanism may already be in the repo, styled and tested.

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

- **Custom properties for tokens:** colours, type sizes and spacing live in CSS custom properties (`--color-accent`, `--space-4`) on `:root`, named in the design rule so every session reuses them. One edit updates the whole site; hard-coded values are how designs drift — and in a big repo the index will happily retrieve ten drifted copies.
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

- **Components, not copies:** retrieve before you build — ask the index for the existing button, card and nav, read them, and extend them. Editing the component updates every instance; a near-copy retrieved from another folder is drift with good search ranking. Keep variant axes orthogonal — type, size, state.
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

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet. Record the direction in the rules so no session flips it.
- **Check three widths:** 390px, 768px, 1440px — in a real browser. A Cosmos summary, a `--print` transcript or a browser MCP screenshot does not replace looking at the page yourself. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Review the diff, not the summary:** walk a Cosmos or Agent Auto change against the actual files and the built page; a claim in a summary is a lead to check, not a result. Checkpoints roll back a section that went wrong. Then commit rules, skill, settings and code together.
- **Staging first:** look at it on a real phone and a real desktop. Commit before any Agent Auto, `--print` or Cosmos run you cannot afford to lose.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Augment notes

- **Index, rule, skill, agent, permission, hook, MCP — seven different jobs.** The Context Engine retrieves; a rule in `.augment/rules/` is law (Always, Auto or Manual); a skill is a procedure loaded when its description matches: this file. A custom agent packages a role with its own prompt and tools. `toolPermissions` bound CLI and Cosmos tool calls; hooks intercept lifecycle events deterministically; MCP servers provide tools, and Augment itself serves retrieval over MCP. Putting this procedure in an Always rule taxes every prompt against the 49,512-character budget; putting always-on law only in a skill means it applies only when the skill loads.
- **Know which Augment your guide describes.** Current: Context Engine plus IDE Agent/Chat, Auggie CLI 1.x (a rewrite — `/settings` replaced `/config`, personas became agents, short tool names, manual rules attachable with `$rule-name` in the CLI), Cosmos cloud agents, skills in `.augment/skills/`, dollar usage. Older guides describe completions and Next Edit as the centre (deprecated for several individual plans on 2026-03-31), credit-based pricing, Auggie 0.x flags, or `.augment-guidelines` as the only instruction file — superseded. Ownership moved too: Harness announced acquiring Cosmos, the Auggie CLI and the Context Engine on 2026-10-08, with the IDE extensions' future less clear — treat version, model and price details in any guide as a dated snapshot and check docs.augmentcode.com.
- **The index is cloud — decide what leaves the machine.** Indexing uploads the workspace to Augment's cloud; `.gitignore` and `.augmentignore` are the gate, and self-hosted Cosmos daemons still leave the index in Augment's cloud. Client code with a no-upload rule does not open in Augment until that is settled, whatever the design deadline.
- **Install:** add the Augment extension in VS Code or the plugin in JetBrains (2026.3-era builds; Vim and Neovim get chat and completions), or `npm install -g @augmentcode/auggie` with Node.js 20 or later, then sign in. Copy this folder to `<workspace>/.augment/skills/augment-design/` (or `~/.augment/skills/`), or clone the collection with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/augment-design/` into place. Start a fresh session, type `/skill:` in Auggie to confirm discovery, then ask for a design.
- **One file first:** for multi-file work, build one file/section first and verify it before the rest.

## Do not

- Do not copy another site's layout, colours, fonts or copy as seen — take the mechanism, restyle it.
- Do not use lorem ipsum or placeholder copy in a delivered design; write real, short copy or say what copy is still needed.
- Do not use placeholder text as a substitute for real content in rules, briefs or trigger instructions either — an unattended agent ships what it was given.
- Do not add a section, colour, font or animation because it looks impressive — every element must serve the one action.
- Do not ship a site you have not looked at in a real browser at mobile width.
- Do not build components with hard-coded values — every visual property binds to a CSS custom property, or the site will drift.
- Do not build a near-copy of a component the index already holds — retrieve, read and extend the original.
- Do not ship a half-built content structure — define fields, add three real items, check the list and single-item page, then publish.
- Do not use a library or framework for something plain CSS and a few lines of JavaScript already do — it hides behaviour and adds weight.
- Do not mix mobile-first and desktop-first breakpoints in one stylesheet — pick one direction and keep it.
- Do not hand Agent Auto, `auggie --print` or a Cosmos trigger a brief without the one action, register and numbers — unattended agents cannot ask what the page is for.
- Do not treat a Cosmos or Agent Auto summary as verification — read the diff and look at the page.
- Do not stuff this procedure into an Always rule — rules share a 49,512-character budget; the skill loads on match.
- Do not make a design rule Manual if the Auggie CLI or Cosmos must obey it — Manual is IDE-only.
- Do not assume `toolPermissions` bound an IDE session — they are enforced by the CLI and Cosmos only.
- Do not open a client workspace before `.augmentignore` excludes what must not be indexed.
- Do not put literal secrets in a committed `.augment/settings.json` — reference environment variables and keep values out of git.
- Do not keep two disagreeing instruction sets — pick `.augment/rules/`, `AGENTS.md` or `CLAUDE.md` as the source of truth and keep the others thin.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/augment-workflow.md` — Context Engine and indexing, IDE modes and checkpoints, Auggie CLI 1.x, skills discovery and precedence, rules and guidelines with their budgets, permissions and settings tiers, hooks, subagents and custom agents, MCP both directions, Cosmos triggers, dollar usage, and the migration table from older Augment guides.
