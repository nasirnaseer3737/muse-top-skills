---
name: kiro-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Kiro workflow (AWS spec-driven IDE, CLI and web; requirements, design and tasks specs in .kiro/specs before code; steering files and AGENTS.md; agent hooks on save and tool events; skills in .kiro/skills, powers and MCP; Supervised vs Autopilot, checkpoints, custom agents and permissions). Use when the user asks to design, redesign or improve a website or landing page in Kiro, or asks for a Kiro design spec, steering file or hook."
license: MIT
compatibility: "Agent Skills standard — Kiro reads this folder natively at .kiro/skills/kiro-design in a workspace (IDE, CLI and web) or ~/.kiro/skills globally (IDE and CLI); the same folder works in Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills) and other agents that read SKILL.md."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Kiro workflow verified 2026-12-22 — AWS agentic IDE on Code OSS plus kiro-cli, web and mobile sharing one agent harness over ACP, spec-driven development with requirements/design/tasks Markdown in .kiro/specs, Requirements-First and Design-First feature specs, bugfix specs, Quick Spec, EARS acceptance criteria, steering in .kiro/steering and ~/.kiro/steering with product/tech/structure foundation files and always/fileMatch/manual/auto inclusion, AGENTS.md always included, hooks as JSON in .kiro/hooks on file, prompt, tool and spec-task events, native skills in .kiro/skills and ~/.kiro/skills with workspace winning, powers bundling skills plus optional mcp.json behind plugin.json, MCP in .kiro/settings/mcp.json merged with user config, Supervised vs Autopilot autonomy, checkpoints per prompt covering agent file-tool edits only, custom agents in .kiro/agents, capability permissions where deny beats ask beats allow (kiro.dev docs and 2026 guides following the official docs checked 2026-12-22)"
---

# Kiro Design

Design a website the way the best sites on the internet do it — with the plan written down before the code exists. Kiro is AWS's agentic development environment: a desktop IDE built on Code OSS (so VS Code settings, themes and Open VSX extensions carry over), plus `kiro-cli` in the terminal, a web app and a mobile app, all talking to one agent harness over the Agent Client Protocol (ACP). Configure steering, hooks, permissions or MCP once in the repo's `.kiro/` folder and every surface follows it. You do not need an AWS account: sign in with GitHub, Google, AWS Builder ID or IAM Identity Center.

**Specs are the difference — use them for design.** Where other agents plan in chat and forget, Kiro writes three Markdown files per feature under `.kiro/specs/<name>/`: `requirements.md` (user stories with EARS acceptance criteria), `design.md` (architecture and implementation approach) and `tasks.md` (discrete, trackable steps). For a website that maps cleanly: requirements hold the one action, audience and measurable acceptance criteria; design holds register, tokens, section order and component inventory; tasks hold one section per task. Specs are designed to be version-controlled — commit them beside the code, and the next redesign starts from the last decision instead of a blank chat.

**Loading this skill in Kiro.** Kiro supports the Agent Skills standard natively. Put the folder at `.kiro/skills/kiro-design/` in the workspace (IDE, CLI and web) or `~/.kiro/skills/` globally (IDE and CLI); a workspace skill wins over a global one with the same name. Kiro loads only names and descriptions at startup and pulls in the full `SKILL.md` when a request matches; type `/kiro-design` to run it directly. In the IDE, **Agent Steering & Skills** in the Kiro panel, **+**, **Import a skill** copies one in from a GitHub subfolder or a local folder.

## When to use

- The user asks for a website, landing page, or page redesign while working in Kiro (IDE, CLI or web).
- The design decisions must be reviewed and committed before code — a client sign-off, a team handover, a redesign with acceptance criteria.
- The user wants design rules as steering files so every session and surface designs the same way.
- The user wants design checks automated — a hook that runs contrast or lint checks when a stylesheet is saved.
- The user wants a scoped design agent with its own tools and permissions.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills).
- The change is a one-line tweak — a full spec for a button colour is process theatre; use chat or Quick Spec.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — write it into requirements, not chat

Before touching a file, pin down four things, then let them become the spec's requirements:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. Set the bounds before the build — spec type, steering, autonomy, hooks

1. **Pick the spec type to match the job.** A new site or a redesign with sign-off: a **Requirements-First** feature spec — behaviour and acceptance criteria first, design derived from them. A rebuild where the architecture is already decided (framework, CMS, token system fixed): **Design-First**. A visual bug — overlap, broken breakpoint, contrast failure: a **bugfix spec** (`bugfix.md` instead of requirements), which guards against regressions. A small, well-understood page where you trust the brief: **Quick Spec**, which generates all three files in one pass without approval stops. Start from the **Spec** button in chat or **+** in the Kiro panel's Specs section. Review each phase before approving the next — approving requirements you have not read is how a spec becomes expensive fiction.
2. **Write acceptance criteria in EARS, with numbers.** Kiro's requirements use `WHEN [condition] THE SYSTEM SHALL [behaviour]`. Design criteria fit it well: "WHEN the page loads at 390px THE SYSTEM SHALL show the primary CTA without horizontal scroll", "WHEN text sits on the accent colour THE SYSTEM SHALL meet 4.5:1 contrast". A criterion with a number can be checked by a hook or a task; "looks modern" cannot.
3. **Steering is always-on design law — keep it short, scope it with inclusion modes.** Workspace steering lives in `.kiro/steering/`, global in `~/.kiro/steering/`; workspace wins on conflict. Generate the foundation files once (**Generate Steering Docs**): `product.md` (purpose, users), `tech.md` (stack, constraints), `structure.md` (file layout, naming) — then correct them, because generated steering describes the repo Kiro found, not the one you want. Add a `design-system.md` steering file with only what must always apply: token names, type scale, breakpoint direction, the one-accent rule, "never lorem ipsum". Front matter controls loading: `always` (default, every interaction), `fileMatch` with a `fileMatchPattern` glob (load design rules only when stylesheets or components are in play — `"**/*.css"`), `manual` (pulled in with `#design-system` in chat or as a slash command), `auto` (loads when the request matches its `name` + `description`). Note CLI V1/V2 only auto-load `always` files; V3 has full inclusion support. Kiro also reads `AGENTS.md` — workspace root, subdirectories, or `~/.kiro/steering/` — always included, no inclusion modes, so a repo set up for other agents works unchanged. The design procedure stays in this skill, loaded on match; stuffing it into steering taxes every request.
4. **Autonomy: Supervised until trust is earned.** The IDE offers **Supervised** mode (review each change) and **Autopilot** (the agent works end to end; everything viewable and revertible afterwards) under Settings → Agent → Agent Autonomy. Design work on a client repo starts Supervised, one spec task at a time; Autopilot is for a task list you have already read, on a committed tree. The CLI has an autonomous mode (`/autonomous on`) that stops asking per shell command and turns on the command sandbox; Kiro Web autonomous mode runs clarification, planning and execution by sub-agents in an isolated sandbox and opens a pull request. **Checkpoints** snapshot automatically on every prompt and restoring one rewinds files and context — but they cover only files changed by the agent's own file tools, not your manual edits, formatter runs, MCP changes or shell edits. Git is still the checkpoint you can trust: commit between spec tasks.
5. **Hooks make design checks automatic — command hooks for proof, prompt hooks for judgement.** Hooks are JSON files in `.kiro/hooks/` (CLI V3 also reads `~/.kiro/hooks/`), activated at session start, running a shell command (in the project root, session context as JSON on stdin) or injecting an agent prompt when an event fires: file created/saved/deleted, prompt submit, before/after tool use, before/after a spec task, turn complete. Two design hooks earn their keep: a `PostFileSave` hook matching `\.(css|scss|tsx)$` that runs the contrast script or style lint, and a pre-spec-task prompt hook that restates the one action and register before each section build. A `PreToolUse` command hook can block a tool call outright — the deterministic guardrail (for example, refusing writes to a tokens file outside a design task). Keep `autoApprove` on MCP tools and hook commands limited to what you would run yourself.
6. **Permissions are capability rules, and deny wins.** Kiro checks every tool call against permission rules — deny beats ask beats allow — across capabilities such as `fs_read`, `fs_write`, `shell`, `web_fetch`, `mcp` and `skill`. A prompt rule ("do not touch the brand tokens") is advice the agent can talk itself out of; a deny rule on the path is enforcement. Put hard design boundaries in permissions, taste in steering. Per-project grants are kept outside the repository, so a cloned project cannot grant itself trust.
7. **MCP and powers: add tools, not noise.** MCP servers live in `.kiro/settings/mcp.json` (workspace) merged with `~/.kiro/settings/mcp.json` (user), workspace winning name clashes; local servers use `command`/`args`/`env`, remote use `url` and `headers` over HTTPS. Reference secrets as `${API_KEY}` environment variables, never literal values in a committed file. **Powers** bundle skills with an optional `mcp.json` behind a `plugin.json` manifest with activation keywords, installed from a marketplace or GitHub and loaded only when relevant — a framework power is how design guidance and its tools arrive together. A browser MCP server limited to navigate/screenshot beats forty tools in every context. **Custom agents** in `.kiro/agents/` (Markdown in the IDE, JSON in the CLI) package a role — model, prompt, tool set, permissions — for example a read-only design reviewer that can screenshot and report but never edit; note steering is not auto-included in a custom agent, add it to the agent's `resources` explicitly.
8. **One spec task per turn, diff reviewed before the next.** `tasks.md` is the build order: hero, proof, services, and so on. Execute one task, read the diff, check it in the browser, then the next. If a task turns out wrong, fix the spec first, then the code — code that disagrees with its spec teaches the next session the wrong lesson.
9. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. Specs, hooks and autonomy move work around; they do not know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. Record the category and the borrowed mechanisms in `design.md` so the choice is reviewable, and give Kiro a screenshot of the current page — `#file`, `#git diff` and `#problems` context tags feed exact state without pasting snippets.

### 4. Structure — the section order that converts

For a business or landing page, use this order unless the user asks otherwise, and write it into `design.md` as the component inventory with one task per section in `tasks.md`:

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

- **Custom properties for tokens:** colours, type sizes and spacing live in CSS custom properties (`--color-accent`, `--space-4`) on `:root`, named in the design steering file so every session reuses them. One edit updates the whole site; hard-coded values are how designs drift.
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
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — run `python3 scripts/check-contrast.py "#111111" "#fafafa"`, or wire it into a `PostFileSave` hook so every stylesheet save re-checks the pairs named in steering.
- **Never:** flat rainbow linear gradients, pure #000 on pure #fff for long body text (use #111 on #fafafa or similar), or more than one accent colour fighting the CTA.

### 8. Components — one component, every state

- **Components, not copies:** build a component once (nav, button, card, footer) and reuse it everywhere; list the inventory in `design.md` so tasks reuse instead of reinventing. Editing the component updates every instance. Keep variant axes orthogonal — type, size, state.
- **Variants:** alternate appearances of one component — a button with Primary, Secondary and Outline variants; a card with Default and Featured; a nav with Desktop and Mobile.
- **Hover and press states:** every primary CTA gets a hover state (fill flood, scale 1.02, or arrow slide) and a press state.
- **Naming:** purpose-based — `btn-primary`, `card-service` — never `btn-blue` or `big-card`.
- **Buttons:** one primary style (solid accent, white text, 12–16px padding, 8px radius unless the register says sharp), one ghost/secondary. The primary button appears once per section at most.
- **Cards:** quiet borders or soft shadow — pick one, never both. Same radius, same padding, same image ratio across all cards.
- **Images:** real photography or real product shots beat stock. Every image gets an `alt` text that says what is in it. One image ratio per section.
- **Social proof:** a face, a name, a company, one sentence. Anonymous quotes with no source are decoration, not proof.
- **Forms:** ask for the fewest fields that complete the job. Every extra field costs conversions.
- **Dependencies counted:** reach for a library or framework only when plain CSS/JS genuinely cannot do it, and keep dependencies named in the project manifest and `tech.md`.

### 9. Motion — one effect per scroll, and it must earn its place

Motion in code is CSS transitions and animations, plus IntersectionObserver or a small animation library for scroll effects.

- **Triggers:** page load, scroll into view, click, hover, pointer move, scroll position. Pick the trigger that matches the moment, not the flashiest one.
- **Rules:** one motion idea per section, never three. Hero: one entrance (fade + slight rise, 0.6–0.8s). Scroll: stagger cards by 60–90ms, never all at once. The CTA never animates in late — it must be visible the moment the section appears.
- **Tailor to breakpoints:** a hover effect that works on desktop does nothing on a phone, so give touch users the same information without the hover.
- **Respect motion:** honour `prefers-reduced-motion` in CSS; the page must still read with motion off.
- **Never:** parallax on body text, infinite loops on the hero, or an animation that delays the one action.

### 10. Content that repeats becomes data, not copy-paste

If the same kind of content appears more than twice (blog posts, team members, services, case studies, products), it is data, not copy-pasted sections:

- **One source of truth:** hold the items in one data file (JSON, a database table, or a CMS collection if the site has one) and render them from one template; define the fields in `design.md` before the task that renders them.
- **Fields first:** define the fields (title, image, date, link, excerpt) before adding items.
- **Slugs:** every item gets a readable URL slug.
- **Check three real items:** add three real items, render the list and the single-item page, and check both before marking the task complete.

### 11. Responsive + accessibility + publish — never call it done from the spec alone

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet. Record the direction in steering so no session flips it.
- **Check three widths:** 390px, 768px, 1440px — in a real browser. A browser MCP server can navigate and screenshot, but it does not replace looking at the page yourself. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Close the spec honestly:** walk the EARS criteria in `requirements.md` one by one against the built page; a criterion not met is a new task or a bugfix spec, not a ticked box. Then commit spec, steering and code together.
- **Staging first:** look at it on a real phone and a real desktop. Commit before any Autopilot or autonomous run you cannot afford to lose.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Kiro notes

- **Spec, steering, skill, hook, power, agent — six different jobs.** A spec is one feature's reviewed plan: `requirements.md`, `design.md`, `tasks.md`. Steering is always-on project law in `.kiro/steering/`, scoped by inclusion mode. A skill is a procedure loaded when its description matches: this file. A hook is the only one that acts unasked, and a command hook is the only deterministic, blocking one. A power bundles skills plus MCP for one technology, loaded on keyword match. A custom agent packages a role with its own model, tools and permissions. Putting design law in a spec buries it in one feature; putting a feature plan in steering taxes every session.
- **Credits are the meter — spend them on judgement.** Kiro runs on monthly credits (Free tier exists; paid plans scale credits per user, extra credits cost per unit, unused plan credits do not roll over — check kiro.dev/pricing for current numbers). The default Auto router mixes frontier and specialised models; you can also pick a named model. Spec phases and design review deserve the strong model; mechanical section builds and hook checks do not. Quick Spec on a trivial change and a full spec on a client redesign is the right way round — reversing them burns credits on process and saves them on thinking.
- **Know which Kiro your guide describes.** Current: IDE 1.x on Code OSS, CLI V3 (`kiro-cli`), web and mobile sharing one harness over ACP, skills in `.kiro/skills/`, powers on the Agent Plugins format, inclusion modes fully supported in CLI V3. Older guides describe the 2025 preview IDE, CLI V1/V2 (only `always` steering auto-loads), and a Kiro with no skills or powers — superseded. Kiro ships changes most weeks; treat version, model and price details in any guide as a dated snapshot and check kiro.dev.
- **Data use depends on how you sign in.** Kiro's FAQ describes content use for service improvement on Free tier and social/Builder ID sign-ins with an opt-out, and not for paid IAM Identity Center or external IdP users. Client material goes in only after checking which sign-in and plan the workspace is on.
- **Install:** download the IDE for macOS (Intel/Apple Silicon), Windows 10/11 or Linux from kiro.dev/downloads, sign in, optionally import VS Code settings and extensions; CLI via `curl -fsSL https://cli.kiro.dev/install | bash`, then `kiro-cli` in the project. Copy this folder to `<project>/.kiro/skills/kiro-design/` (or `~/.kiro/skills/`), or clone the collection with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/kiro-design/` into place, or use **Import a skill** in the Kiro panel. Start a fresh session so discovery picks it up, then ask for a design or type `/kiro-design`.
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
- Do not approve a spec phase you have not read — an unread spec is expensive fiction, not a plan.
- Do not write a full spec for a one-line tweak, or Quick Spec a client redesign that needs sign-off.
- Do not stuff this procedure into steering — steering is sent on its inclusion rules; the skill loads on match. Scope design steering with `fileMatch` instead of `always` where you can.
- Do not rely on a prompt rule for a hard boundary — permissions deny beats ask beats allow; put enforcement there, taste in steering.
- Do not treat checkpoints as version control — they cover only the agent's own file-tool edits; commit between spec tasks.
- Do not put literal secrets in `.kiro/settings/mcp.json` — reference `${ENV_VAR}` and keep the value in the environment.
- Do not mark a spec task or EARS criterion complete against a page you have not looked at.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/kiro-workflow.md` — surfaces and the shared harness, spec types and EARS, steering inclusion modes and foundation files, hooks and their events, skills/powers/MCP locations and merging, autonomy modes and checkpoint limits, custom agents and capability permissions, credits and data-use notes, and the migration table from older Kiro guides.
