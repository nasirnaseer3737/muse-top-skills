---
name: continue-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Continue workflow (Chat plans with no tools, Plan explores read-only, Agent builds with per-tool permission, models split by role in config.yaml, design rules in .continue/rules with glob scoping, prompts as slash commands, context providers, MCP servers, cn CLI headless checks). Use when the user asks to design, redesign or improve a website or landing page in Continue (VS Code, JetBrains or the cn CLI), or asks for a Continue design workflow."
license: MIT
compatibility: "Agent Skills standard — Continue has no confirmed native SKILL.md discovery, so load this skill the Continue way: copy its body into .continue/rules/ as a glob-scoped rule, pass it to the CLI with cn --rule, or wrap it as a prompt; the same folder works natively in Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex (.agents/skills), Cline (.cline/skills), Kilo Code (.kilo/skills or .agents/skills) and other agents that read SKILL.md."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Continue workflow verified 2026-12-19 — Apache-2.0 assistant for VS Code, JetBrains and the cn terminal agent, acquired by Cursor June 2026 with a final 2.0.0 extension/plugin release and CLI 1.5.47, repository read-only and unmaintained, Hub and accounts gone so local config.yaml with your own keys is the only route, models split by role (chat, edit, apply, autocomplete, embed, rerank), Chat with no tools / Plan read-only / Agent with all tools cycled by Cmd/Ctrl+., rules in .continue/rules with name/globs/alwaysApply/description frontmatter loaded lexicographically, AGENTS.md family read as an always-on rule, prompts in config.yaml or .continue/prompts as slash commands, context providers, MCP servers in config.yaml or .continue/mcpServers, tool policies allow/ask/exclude in permissions.yaml with headless Bash allowed by the CLI source despite the docs, cn check agents in .continue/agents (Continue docs and 2026 guides checked 2026-12-19)"
---

# Continue Design

Design a website the way the best sites on the internet do it — with the right mode for each phase and models assigned by role. Continue is an Apache-2.0 coding assistant that runs inside VS Code and JetBrains and as the `cn` terminal agent. Its whole idea is configuration you own: models, rules, prompts, context and MCP servers live in a local `config.yaml`, so code only goes to the providers you choose — Anthropic, OpenAI-compatible endpoints, Mistral, Gemini, or a local Ollama/LM Studio that never leaves the machine.

**Know the status before you build on it.** Continue was acquired by Cursor in June 2026. The June 2026 releases — extension/plugin 2.0.0, CLI 1.5.47 — are final, the repository is read-only and unmaintained, and the Continue Hub and accounts are gone: `hub.continue.dev` no longer resolves and `cn login` was removed. What remains works well from local configuration only, which is what this skill describes. Tutorials that start with Hub sign-in or `uses: owner/name` blocks describe a product that no longer exists. For a new team setup, compare a maintained agent first; for an existing Continue install, this workflow keeps it productive.

**Loading this skill in Continue.** Continue has no confirmed native Agent Skills discovery — there is no documented `.continue/skills/` that the core reads. Load it the Continue way instead:

```text
<project>/.continue/rules/10-design.md   (copy this file's body in, keep the rule frontmatter below)
cn --rule path/to/continue-design/SKILL.md   (CLI, per run)
```

Give the rule file frontmatter so it only attaches when design files are in context:

```markdown
---
name: Design system
globs: ["**/*.css", "**/*.html", "**/*.tsx"]
alwaysApply: false
---

<this skill's body>
```

In agents that read the standard, the same folder installs natively at `.agents/skills/continue-design/`, `.claude/skills/continue-design/` or the matching path.

## When to use

- The user asks for a website, landing page, or page redesign while working in Continue.
- The user wants the design argued out in Chat or Plan mode before Agent mode touches a file.
- The user wants design rules committed in `.continue/rules/` so the whole team gets the same setup.
- The user wants a repeatable design pass as a prompt (slash command) or a `cn check` agent over the diff.
- The user is keeping a frozen Continue install useful after the Cursor acquisition.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills).
- The user needs Hub features, hosted checks or account sync — those shut down with the acquisition; say so plainly.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — 4 questions, answered from the request

Before touching a file, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. One mode per phase — and assign models by role

1. **Chat argues, and cannot touch anything.** Chat mode has no tools at all. Use it to settle the register, the section order and the token list against the brief — a conversation where nothing can be edited is where bad directions die cheaply.
2. **Plan explores read-only.** Plan mode gets read-only tools: it can read the existing stylesheets, components and tokens and report what the design must fit into, without changing a line. Ask it for the file plan — which files, which tokens, which components get reused.
3. **Agent builds, asking per tool.** Agent mode has every tool and asks permission before each call by default. Cycle modes with Cmd/Ctrl+. in the IDE; open the panel with Cmd/Ctrl+L (VS Code) or Cmd/Ctrl+J (JetBrains). Build one section per task so each diff is one reviewable section, and read the diff before approving the next call.
4. **Inline Edit for the small move.** Select the CSS or markup, Cmd/Ctrl+I, and say the change ("tighten this hero padding to the spacing scale"). Edit is for one selection; Agent is for one section; never use Agent for a one-line tweak you can see.
5. **Models are assigned by role, not by loyalty.** In `~/.continue/config.yaml` each model carries `roles:` — `chat`, `edit`, `apply`, `autocomplete`, `embed`, `rerank`. Give `chat`/`edit`/`apply` to a strong reasoning model, `autocomplete` to a small fast one (Codestral, `qwen2.5-coder:1.5b`) — a chat model makes a poor completion model and a completion model makes a poor designer. Without `roles`, a model defaults to chat/edit/apply/summarize. Agent mode needs tool calling: Continue detects it for most models, but a self-hosted model it does not recognise needs `capabilities: [tool_use]`, or Agent and Plan show as not supported.
6. **Rules travel with the repo; keys never do.** Commit `.continue/rules/` (Markdown, lexicographic load order — number them `01-`, `02-`) and `.continue/mcpServers/` so the team shares the setup. Frontmatter `globs` attaches a rule only when matching files are in context, `alwaysApply: true` forces it, and `alwaysApply: false` plus a `description` lets Agent mode pull it in when the task matches. Rules apply to Chat, Edit and Agent requests — not to autocomplete or apply. API keys go in `.env` files referenced as `${{ secrets.NAME }}`, looked up in the workspace `.env`, then `.continue/.env`, then `~/.continue/.env`, then the process environment — and the IDE extensions cannot read shell-exported variables, so use the `.env` file there. A project `.env` that defines the same name for the app wins over yours; check before blaming the key.
7. **AGENTS.md is read too — keep it as the portable layer.** Continue loads the first of `AGENTS.md`, `AGENT.md`, `CLAUDE.md` at the workspace root as an always-on rule alongside `.continue/rules/` (the CLI also reads `CODEX.md` from the working directory). Put the constraints every tool should obey there; it is the file that survives your next tool switch, which matters more than usual for a frozen product.
8. **Prompts are your repeatable design passes.** Define prompts in `config.yaml` under `prompts:` or as files in `.continue/prompts/`; they appear as slash commands (`/responsive-check`, `/contrast-audit`). A prompt that runs the step-11 checklist beats retyping it. The old `customCommands` and `config.json` are deprecated — `config.yaml` with `name`, `version`, `schema: v1` is the format everything reads.
9. **Context providers aim the model; indexing is dead.** Reference `@File`, `@Code`, `@Git Diff`, `@Terminal`, `@Current File` to put exactly the stylesheet, component or diff in front of the model. `@Codebase`, `@Folder` and `@Docs` indexing are deprecated — Agent mode explores the repo with its own tools, and project knowledge belongs in rule files, not an index nobody maintains.
10. **Tool policies are three words: allow, ask, exclude.** Read-only tools default to `allow`; `Edit`, `MultiEdit`, `Write` and `Bash` default to `ask`. Persistent policies live in `~/.continue/permissions.yaml` and accept patterns like `Write(**/*.css)`. Headless is the trap: the docs say `ask` tools are excluded in `cn -p` runs, but the CLI source allows `Bash` and MCP tools without asking. Plan every headless run as if the source is right — pass `--exclude Bash`, allow only the write tools the job needs (`--allow Write --allow Edit --allow MultiEdit`; the edit tool's name depends on the model family, so allow both), and treat `--auto` as disposable-checkout-only. `--readonly` blocks file writes but still allows `Bash`, so it is not read-only for anything a shell command can change; both flags override `--allow`/`--exclude`/`permissions.yaml` entirely.
11. **Checks review the diff.** `cn check` runs Markdown-defined agents from `.continue/agents/*.md` against your git diff, each in an isolated worktree, reporting pass/fail with optional patches (`--patch`, `--fix`, `--format json`). A design check agent that flags hard-coded colours, missing alt text and off-scale spacing catches drift before review. Hub-configured checks are gone; local agents are the route.
12. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. Modes police access; they do not know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. Attach a screenshot in Chat — a vision-capable model reading the page beats a paragraph describing it.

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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section as semantic HTML (`<header>`, `<section>`, `<footer>`) inside a container (max-width 1200–1280px) so the layout holds at every breakpoint. Agree this order in Chat; build one section per Agent task.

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
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify before calling the design done — run `python3 scripts/check-contrast.py "#111111" "#fafafa"` and paste the result into the task, or have Agent mode run it and show the output. It checks the same pairs the visitor will see live.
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
- **Check three widths:** 390px, 768px, 1440px — in a real browser. Continue has no browser of its own; an MCP browser server can drive a page, but it does not replace looking at the page yourself. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Staging first:** look at it on a real phone and a real desktop. Review the final `@Git Diff` before committing; Continue keeps no checkpoints of its own, so Git is the safety net — commit before an Agent task you cannot afford to lose.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Continue notes

- **Modes are permission profiles first, personas second.** Chat cannot act, Plan cannot write, Agent asks per tool. Design work exploits that directly: argue where nothing can change, explore where nothing can be written, build where every call is approved. Inline Edit (Cmd/Ctrl+I) and tab autocomplete sit outside the modes — small, fast, selection-sized.
- **Know which Continue your config describes.** Current and final: `config.yaml` (name/version/schema), roles, `.continue/rules`, `.continue/prompts`, `.continue/mcpServers`, `.continue/agents`, `permissions.yaml`, local keys, no account. Gone: Hub blocks (`uses: owner/name`), `cn login`, hosted checks, account sync. Deprecated: `config.json`, `customCommands`, `@Codebase`/`@Folder`/`@Docs` indexing. The docs site is still up but still tells you to run `cn login` — trust the final release's behaviour over the docs where they disagree, especially headless permissions.
- **Rules, prompts, agents — three different jobs.** Rules in `.continue/rules/` load when their globs match: short constraints, committed. Prompts are slash commands you invoke: repeatable procedures. Check agents in `.continue/agents/` review the diff in CI or locally. This skill is a procedure, so in Continue it lives as a glob-scoped rule or a prompt — never as an always-on rule taxing every request, and never stuffed into `config.yaml` inline rules.
- **Your keys, your providers, your risk.** The software is free and Apache-2.0; you pay providers directly, or nothing with Ollama/LM Studio, in which case code never leaves the machine. With a hosted provider every prompt and attached file goes to that provider. Models released after June 2026 are untested with the frozen code — a new model ID may work, but tool-calling detection and apply behaviour are on you to verify. No security fixes are coming; keep the install off untrusted code and review MCP servers like dependencies.
- **MCP adds tools, name them in the prompt.** Servers live under `mcpServers:` in `config.yaml` or as files in `.continue/mcpServers/` — `type: stdio` with a command, `sse` or `streamable-http` with a URL — and run in Agent mode under the same allow/ask/exclude policies. A browser MCP server is the closest Continue gets to visual verification; it still does not replace your own eyes at 390px. Every enabled server adds its tool definitions to every Agent request, so disabling unused servers is a direct cost saving.
- **The CLI is the same agent without the editor.** `npm install -g @continuedev/cli` (Node 20+), then `cn` interactively, `cn --config ./team.yaml` for another config, `cn --rule ./docs/style.md` for extra rules, `cn --resume` / `cn ls` for sessions, `cn -p "..."` headless with `--format json` for scripts. The final README recommends the CLI over the JetBrains plugin. Piped stdin quirks: with a prompt argument, piped input is ignored in 1.5.47, and `-p` must come last when the prompt itself is piped.
- **Invoke:** in Continue, the glob-scoped rule attaches itself when design files are in context, or run your design prompt as a slash command. Elsewhere, install the folder at `<project>/.agents/skills/continue-design/` or the matching native path — or install it straight from GitHub with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/continue-design/` into place.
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
- Do not plan a redesign in Agent mode and let full access improvise the register — argue it in Chat, explore it in Plan, then build.
- Do not run `cn -p` or `--auto` on trust — headless Bash and MCP tools run without asking in the final CLI source, whatever the docs say; exclude what the job does not need.
- Do not follow Hub-era tutorials — `cn login`, `uses: owner/name` blocks and hosted checks shut down with the Cursor acquisition.
- Do not put API keys in `config.yaml`, rules, prompts, agents or any committed file — keys belong in git-ignored `.env` files referenced as `${{ secrets.NAME }}`.
- Do not assume a post-June-2026 model works — verify tool calling and apply behaviour yourself; nobody is patching the frozen release.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/continue-workflow.md` — final-release status after the Cursor acquisition, config.yaml and model roles, the three modes as permission profiles, rules/prompts/agents file map, context providers, tool policies and the headless trap, MCP, cn check, costs and the migration table.
