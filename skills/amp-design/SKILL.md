---
name: amp-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with an Amp workflow (threads you can share and resume, model selector with Staff Pick, AGENTS.md guidance with subtree files and glob-scoped mentions, skills in .agents/skills with hosted personal and workspace repositories, settings in .amp/settings.json, MCP servers bundled in skills, orbs and runners, execute mode). Use when the user asks to design, redesign or improve a website or landing page in Amp, or asks for an Amp design workflow."
license: MIT
compatibility: "Agent Skills standard — Amp reads this folder natively at .agents/skills/amp-design in a project, ~/.config/agents/skills or ~/.agents/skills on one machine, or in a hosted personal/workspace skills repository; the same folder works in Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills), Cline (.cline/skills), Kilo Code (.kilo/skills or .agents/skills) and other agents that read SKILL.md."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Amp workflow verified 2026-12-20 — hosted coding agent from ampcode.com, spun out of Sourcegraph December 2025, CLI plus desktop and mobile apps, threads with URLs that sync and can be shared or referenced as @T-id, model selector with Staff Pick default replacing the old four-mode Dial and the older smart/rush/deep modes, AGENTS.md always-on from cwd and parents with subtree files loaded on read and AGENT.md/CLAUDE.md fallback, skills native in .agents/skills with eleven-source precedence and hosted personal/workspace repositories, settings user ~/.config/amp/settings.json versus workspace .amp/settings.json with sensitive keys ignored in workspace files, MCP under amp.mcpServers or bundled in a skill via mcp.json/mcpServers with tools hidden until load, orbs and self-hosted runners, execute mode amp -x and amp -ox, tools run without asking by default so bounds come from settings and tool.call policy plugins (Amp docs skills/agents-md/settings pages and 2026 guides checked 2026-12-20)"
---

# Amp Design

Design a website the way the best sites on the internet do it — in a thread you can share, resume and hand to a teammate. Amp is a hosted coding agent: it runs in your terminal, on a cloud machine it creates for the thread (an orb), or on a runner you host yourself. It began inside Sourcegraph and has been an independent company since December 2025. Amp is not tied to one model vendor — you pick a model and effort per thread, or leave the thread on Staff Pick, the model the Amp team currently recommends.

**The thread is the unit of work.** Every conversation is a thread with its own URL (`ampcode.com/threads/T-…`) that syncs to your account. A design thread holds the brief, the screenshots, the diffs and the cost in one place: share it unlisted for review, reference it from another thread as `@T-…`, continue it on another machine with `amp threads continue T-…`, or export it with `amp threads markdown T-…`. Threads started outside a workspace are private by default; check visibility before a client link goes anywhere.

**Loading this skill in Amp.** Amp reads the Agent Skills standard natively. Project skills live at `.agents/skills/` and are committed with the project; `amp skill add <source>` installs from a GitHub repository, a Git URL or a local path, and `--global` puts it under `~/.config/agents/skills/` on one machine. Personal and workspace skills live in hosted Git repositories that follow you everywhere. The model decides when to load a skill from its `name` and `description` — Amp removed user-invokable skills in May 2026, so there is no slash-command trigger to rely on; a sharp description is the trigger. Verify discovery with `amp skills list` (add `--json` for machine-readable output).

## When to use

- The user asks for a website, landing page, or page redesign while working in Amp.
- The design work should live in a shareable thread, run on an orb while the user does something else, or be reviewed by a teammate from the thread URL.
- The user wants design guidance committed as `AGENTS.md` so every thread in the repo designs the same way.
- The user wants this skill in a personal or workspace skills repository so it follows them across machines and projects.
- The user wants a scripted design pass in CI with execute mode (`amp -x`).

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills).
- The user cannot use a hosted agent at all (no Amp account, code must never leave the machine) — a local agent fits better; say so plainly.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — 4 questions, answered from the request

Before touching a file, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions. Put the four answers at the top of the thread — the thread is the record the reviewer reads later.

### 2. One thread per design job — and set the bounds before it runs

1. **Start on Staff Pick, switch with intent.** New threads start on Staff Pick unless the default is changed under Settings → Model Selector → New Threads Start On (Staff Pick, Last Choice, or a fixed model). Press Ctrl+S to pick a model and use the arrow keys for effort. Switching model mid-thread is allowed, but the first message after a switch costs more because the prompt cache belongs to one model — choose before the long build, not during it. Older guides describe a four-mode Dial (low/medium/high/ultra) or smart/rush/deep modes; the model selector replaced them.
2. **AGENTS.md is always-on guidance — design rules belong there.** Amp always includes `AGENTS.md` from the working directory and its parents up to `$HOME`, plus personal `~/.config/amp/AGENTS.md` and `~/.config/AGENTS.md`; subtree `AGENTS.md` files load when the agent reads a file in that subtree, so `src/components/AGENTS.md` can carry component rules that only attach where they apply. In a directory with no `AGENTS.md`, Amp loads `AGENT.md` or `CLAUDE.md` instead, and it also includes Claude Code rules in `.claude/rules/` at the workspace root. Mention other files from `AGENTS.md` with `@docs/*.md`; give a mentioned file `globs` frontmatter so it loads only when matching files are read — that is how a long design-token doc stays out of unrelated threads. Existing threads pick up guidance changes on Reload Configuration (`thread: reload configuration` in the CLI), after an hour idle, or on resume.
3. **Skills load on the model's judgement — write the description like a trigger.** Amp lists every discovered skill's `name` and `description` for the model and loads the body only when invoked. Precedence is first match wins across eleven sources, and it surprises people: `~/.config/agents/skills/`, `~/.agents/skills/` and `~/.config/amp/skills/` all beat the project's `.agents/skills/`, which beats `.claude/skills/`; hosted personal and workspace repositories come after local folders, official Amp skills last. A stale personal copy therefore hides the project copy — when the wrong version loads, run `amp skills list` and check where each skill came from before editing anything. `amp.skills.disableClaudeCodeSkills` skips the Claude-compatible folders; `amp.skills.disableGlobalAgentsSkills` skips the two global agents folders. Local directories are searched recursively up to five levels deep.
4. **Settings: user file for safety, workspace file for the project.** User settings live in `~/.config/amp/settings.json` (or `.jsonc`); workspace settings in the nearest `.amp/settings.json`, searched upward to the repository root. Workspace values win, except `amp.keymap` where user entries win. Every key carries the `amp.` prefix. The keys that matter for design work: `amp.tools.disable` (tool names, `builtin:` prefix, `*` globs), `amp.mcpServers`, `amp.showCosts`, and the two skill toggles above. Sensitive keys — `amp.url`, `amp.proxy`, `amp.runner.env.enabled`, `amp.dangerouslyAllowAll`, `amp.mcpPermissions`, `amp.mcpTrustedServers`, `amp.workspaces` — are ignored in workspace settings on purpose, so a repository cannot choose them for you; set them in user or managed settings.
5. **Amp does not ask before running tools by default — bound it deliberately.** Out of the box, tools and shell commands run without approval. Bounds come from three places: `amp.tools.disable` for tools that should not exist in the thread, `amp.mcpPermissions` in user settings for which MCP servers may run (first matching rule wins; a server with no matching rule is allowed, so end with a blocking rule and allow-list what you install), and a `tool.call` policy plugin in `.amp/plugins/` or `~/.config/amp/plugins/` that can allow, reject, rewrite or ask to confirm before each tool call. For an unfamiliar or risky repository, run the thread on an orb or in a disposable checkout instead of your main machine. Never put `AMP_API_KEY` or other secrets in `AGENTS.md`, committed settings, or prompts.
6. **MCP servers: bundle them in the skill, not in every thread.** Servers go under the single dotted key `amp.mcpServers`, or `amp mcp add <name> -- <command>` / a URL. Amp recommends bundling a server in the skill that needs it — a sibling `mcp.json` or the `mcpServers` frontmatter field (frontmatter wins if both exist) — so its tools stay hidden until the skill loads; note Amp still starts the server as soon as it discovers the skill. Use `includeTools` with names or globs to expose only the tools the design job needs (a browser server limited to navigate/screenshot/click/fill beats forty tools in every context). Local servers start in the thread's working directory, not the skill directory; `${AMP_SKILL_DIR}` in command/args/env points at the skill folder. Workspace MCP servers need approval (`amp mcp approve`); orbs ask separately.
7. **Orbs and runners move the work, not the judgement.** `amp -ox` sends the prompt to a cloud orb and prints the thread URL while the agent keeps working — good for a long section-by-section build or a redesign sweep. A runner is your own machine serving threads. Orb threads cannot read files on your computer, so importing local skills or assets happens from a CLI thread on that machine. Commit before handing a build to an orb; the diff in the thread is what you review when it returns.
8. **Execute mode is for scripted passes.** `amp -x "<prompt>"` runs one prompt and exits (redirecting stdout turns it on by itself); `--model` and `--effort` pick the model for the run, and `--effort` needs `--model`. In CI use an access token from Settings as `AMP_API_KEY` (it starts with `sgamp_`); the `amp login` session token expires within an hour and the CLI rejects it there. A scripted contrast or responsive audit fits execute mode; open-ended design judgement does not.
9. **One section per message, diff reviewed before the next.** Amp will happily rebuild the whole page in one thread turn. Ask for one section, read the diff in the thread, then ask for the next — the thread history stays a readable record of decisions instead of one giant change nobody can review.
10. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. Threads, orbs and model choice move work around; they do not know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. Attach a screenshot to the thread — a vision-capable model reading the page beats a paragraph describing it, and the screenshot stays in the thread for the reviewer.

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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section as semantic HTML (`<header>`, `<section>`, `<footer>`) inside a container (max-width 1200–1280px) so the layout holds at every breakpoint. Agree this order in the thread before the first edit; build one section per message.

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
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — run `python3 scripts/check-contrast.py "#111111" "#fafafa"` in the thread and keep the output in the thread, or paste the result yourself. It checks the same pairs the visitor will see live.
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

### 11. Responsive + accessibility + publish — never call it done from the thread alone

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet.
- **Check three widths:** 390px, 768px, 1440px — in a real browser. A browser MCP server bundled in the skill can navigate and screenshot, but it does not replace looking at the page yourself. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Staging first:** look at it on a real phone and a real desktop. Review the thread's final diff before committing; Amp keeps no checkpoints of its own, so Git is the safety net — commit before a thread (or an orb run) you cannot afford to lose.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Amp notes

- **Threads, guidance, skills — three different jobs.** A thread is one job's record: brief, screenshots, diffs, cost, shareable by URL. `AGENTS.md` is always-on guidance every thread in scope obeys: short constraints, committed. A skill is a procedure the model loads when the description matches: this file. Design tokens that must always apply go in `AGENTS.md` (or a glob-scoped mentioned file); the design procedure stays in the skill, never stuffed into `AGENTS.md` taxing every thread.
- **Hosted skill repositories follow you; local folders win ties.** Personal skills are available everywhere you use Amp and workspace skills to everyone in the workspace, each scope in its own Git repository — ask Amp in a thread to create, import or update one, and it prepares the change and asks before pushing. Direct edits put each skill in a top-level directory with `SKILL.md` directly inside, directory name matching frontmatter `name`. Limits: 200 skills per repository (a push beyond that silently keeps only the first 200 alphabetically), 200 files per skill, 10 MiB per file, 25 MiB per skill and per repository, text files only. Local skills mask repository skills of the same name, so a machine-local edit can shadow the team version without any warning — check `amp skills list` sources when behaviour differs between machines.
- **Know which Amp your guide describes.** Current: model selector with Staff Pick, threads/orbs/runners, native skills with hosted repositories, `tool.call` policy plugins, desktop and mobile apps, editor extensions being retired in favour of the CLI and orbs. Gone or replaced: the smart/rush/deep modes, the four-mode Dial, custom slash commands (replaced by skills), user-invokable skills (removed May 2026), the old `AGENT.md` singular convention. A guide that starts with modes or commands describes an older Amp.
- **Hosted means hosted — price and privacy both.** Amp needs an account and credits (or your ChatGPT/Claude subscription, or your own API keys); `amp.showCosts` keeps the per-thread cost visible. Prompts, files and thread history sync to ampcode.com, and orb threads run on Amp's machines — Amp reports SOC 2 Type II and redacts common secret formats before they enter threads, but client code under an NDA that forbids hosted agents does not belong in a thread. Check visibility before sharing a thread URL outside the team.
- **MCP adds tools, name them in the prompt.** Fewer exposed tools means better model performance: bundle the server in the skill, set `includeTools`, and approve workspace servers deliberately. Remote MCP tool permission (Allow / Ask First / Disabled) is per server in settings; Ask First makes the thread owner approve each call.
- **Install:** `curl -fsSL https://ampcode.com/install.sh | bash` for the CLI on macOS, Linux or WSL; native desktop apps exist too, including Windows. Then `amp skill add` this skill from GitHub, or copy the folder to `<project>/.agents/skills/amp-design/` — or clone the collection with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/amp-design/` into place. Reload with `thread: reload configuration` so an open thread rescans skills, guidance, plugins and settings; running `amp skills list` in another shell does not reload an existing session.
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
- Do not expect a slash command to trigger this skill — Amp removed user-invokable skills; the description is the trigger, so keep it sharp.
- Do not run an unbounded thread on a trusted machine — tools run without asking by default; disable tools, set MCP permissions, add a policy plugin, or use an orb.
- Do not put sensitive keys in workspace `.amp/settings.json` expecting them to work — Amp ignores them there by design; user settings is the place.
- Do not put `AMP_API_KEY`, tokens or secrets in `AGENTS.md`, committed settings, prompts or thread messages.
- Do not share a thread URL before checking its visibility — private, unlisted and public are different promises to a client.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/amp-workflow.md` — threads/orbs/runners, model selector history, AGENTS.md loading rules, skill precedence and hosted repositories, settings files and ignored keys, tool bounds and policy plugins, MCP in skills, execute mode, costs and the migration table.
