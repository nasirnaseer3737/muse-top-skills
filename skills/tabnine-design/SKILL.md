---
name: tabnine-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Tabnine workflow (enterprise Agent, Chat and completions in VS Code, JetBrains, Eclipse and Visual Studio, guidelines in .tabnine/guidelines with Admin Console override, skills in .tabnine/skills, MCP in .tabnine/mcp_servers.json, Context Engine, provenance checks, private or air-gapped deployment, and the OpenCode-based terminal distribution replacing the legacy CLI). Use when the user asks to design, redesign or improve a website or landing page in Tabnine, or asks for a Tabnine guideline, skill or MCP setup."
license: MIT
compatibility: "Agent Skills standard — Tabnine reads this folder at .tabnine/skills/tabnine-design in a project or ~/.tabnine/skills globally; the same folder works in Claude Code, Cursor, Codex and other agents that read SKILL.md. The IDE Agent reads guidelines from .tabnine/guidelines, not AGENTS.md."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Tabnine workflow verified 2026-12-25 — Tricentis acquisition announced 2026-07-30 with Enterprise Context Engine joining its Agentic Quality Engineering Platform, pricing page redirecting to a Tricentis contact form since late Sept 2026 with last public list Code Assistant $39 and Agentic Platform $59 per user per month annual plus model consumption, IDE Agent/Chat/completions in VS Code 1.93.1+, JetBrains 2023.3+, Eclipse 4.28+ and Visual Studio 2022/2026, guidelines as Markdown in .tabnine/guidelines or ~/.tabnine/guidelines at roughly 500 lines per file with Admin Console org guidelines overriding personal ones within 15 minutes or on restart and Coaching Guidelines for review standards, skills as SKILL.md folders in .tabnine/skills or ~/.tabnine/skills loaded when relevant, IDE Agent not reading AGENTS.md or CLAUDE.md, MCP in .tabnine/mcp_servers.json or ~/.tabnine/mcp_servers.json under admin governance, Context Engine indexing connected GitHub/GitLab/Bitbucket/Perforce repositories with Jira context, deployment as secure SaaS or Enterprise VPC/on-premises/fully air-gapped Kubernetes, no-train-no-retain with ephemeral processing and Tabnine Protected trained only on permissively licensed code plus provenance/attribution checks against public GitHub, admin-chosen third-party Claude/GPT/Gemini/open-weight models whose privacy terms may differ, legacy Tabnine CLI in maintenance mode since 6.6 with critical updates only through 2026-12-31 and replacement Tabnine plugin for OpenCode installing a managed OpenCode under ~/.tabnine/opencode launched as tabnine with provider locked to Tabnine, built-in tabnine-context and tabnine-coaching MCP servers, TABNINE_TOKEN for scripts and CI, tool/MCP/model/quota governance from the Admin Console (docs.tabnine.com as read in 2026 guides checked 2026-12-13 to 2026-12-22, plus pricing archives captured Sept 2026)"
---

# Tabnine Design

Design a website the way the best sites on the internet do it — inside Tabnine, whose whole pitch is governance: an enterprise assistant that can run in your VPC, on your servers, or fully air-gapped, with an admin deciding which models, tools, MCP servers and guidelines every developer gets. Tabnine reaches you three ways: **completions** as you type, **Chat** for questions about the codebase, and an autonomous **Agent** in the IDE (VS Code, JetBrains, Eclipse, Visual Studio) that edits across files and checks in for approval on larger steps — plus a terminal distribution built on OpenCode. Design work uses that governance honestly: guidelines keep every session on the same design system, but no policy layer knows what the page is for.

**Pick the surface by who reviews the diff.** Register, hierarchy and the one action are decided with a human reading changes — Agent in the IDE, one section per turn, approving each larger step. Chat earns its keep on questions: where is this component, what tokens exist, why does this layout break. Completions finish the line you are writing; they do not design a page. Headless or CI agents fit only work checkable mechanically, and CI use needs a vendor conversation — the licence is one user per seat.

**Loading this skill in Tabnine.** Skills are `SKILL.md` folders loaded only when relevant. Put this folder at `<project>/.tabnine/skills/tabnine-design/` to share it with the team, or `~/.tabnine/skills/` for every project. The IDE Agent does **not** read `AGENTS.md` or `CLAUDE.md` — its always-on instructions are Markdown guidelines in `.tabnine/guidelines/` (project) or `~/.tabnine/guidelines/` (personal), and org guidelines set in the Admin Console override your personal ones without any repo change. So this procedure lives in the skill, the design law lives in a guideline file, and if the repo also carries `AGENTS.md` for other tools, mirror the design sections into `.tabnine/guidelines/design.md` and keep the two in sync manually. The terminal distribution is standard OpenCode underneath, so it also reads your existing OpenCode configuration — but its model provider is locked to Tabnine.

## When to use

- The user asks for a website, landing page, or page redesign while working in Tabnine (IDE Agent or the OpenCode-based terminal).
- The team needs design guidelines in `.tabnine/guidelines/` so every Agent session designs the same way, possibly under Admin Console governance.
- Client code must stay inside a private, VPC or air-gapped deployment while design work still gets an agent.
- The user wants MCP servers (browser screenshot, design tokens, docs) wired into Tabnine within an admin allow-list.
- A project already carries `AGENTS.md` and design work moves into Tabnine without losing those rules.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills).
- The change is a one-line tweak — dispatching the Agent for a button colour wastes governed quota; edit it, or let completions finish it.
- The user is a solo developer expecting a published self-serve price — Tabnine is sold to organisations through sales since the Tricentis acquisition; say so plainly.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — four answers before the Agent is dispatched

Before touching a file, pin down four things, and write them where the Agent will read them (step 2), not only in chat:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions. A ticket-driven or headless run gets the same four answers verbatim in its instruction — an agent woken by a Jira issue cannot ask what the page is for.

### 2. Set the bounds before the build — guidelines, model, tools, deployment, cost

1. **Guidelines are always-on design law — split by concern, keep each file short.** Project guidelines live in `.tabnine/guidelines/*.md`, personal ones in `~/.tabnine/guidelines/`; they are injected at the start of every Agent session, so an oversized file taxes every task. Keep each file around 500 lines or less and split by topic: `design.md` for tokens, type scale, breakpoint direction and the one-accent rule; `testing.md`, `error-handling.md` and so on beside it. **Coaching Guidelines** carry review standards — what a reviewer would flag — and suit design review rules (contrast minimums, no hard-coded colours). Remember the precedence trap: org guidelines from the Admin Console override personal ones org-wide, propagate within about 15 minutes or on restart, and leave no diff in the repo. If the Agent suddenly stops following your design guideline, check the Admin Console before debugging your files.
2. **The model is an admin choice, and privacy follows the model.** Admins specify which models the organisation may use — Tabnine's own Protected model (trained only on permissively licensed code) plus third-party Claude, GPT, Gemini and open-weight options whose privacy terms may differ from Tabnine's no-train-no-retain policy. Pick the strongest allowed model for register, hierarchy and copy; a cheaper one for section builds to an agreed brief. If client code has a no-third-party rule, that is a model allow-list question for the admin, settled before the first design chat — not a prompt instruction.
3. **Tool and MCP governance bounds the Agent.** Native tools get allow, ask-before or block rules; MCP servers are limited to an admin allow-list, and in the OpenCode-based terminal those policies are enforced with local overrides blocked. Design work needs file edits, a build or preview command, and ideally one browser MCP server limited to navigate and screenshot. Ask for exactly that; a blocked tool mid-build is a policy answer, not a bug to work around.
4. **MCP config lives in `.tabnine/mcp_servers.json`.** Project root or `~/.tabnine/mcp_servers.json`, each server a `command` with optional `args` and `env`; a project folder must be open or the MCP engine stays dormant. Every server adds tool definitions to context, so one browser server beats forty tools. Reference secrets through environment variables, never literal keys in a committed config. The terminal distribution adds two built-ins: `tabnine-context` (remote codebase search) and `tabnine-coaching` (the organisation's guidelines) — use them before adding duplicates.
5. **Context Engine decides what the Agent can find.** Connected repositories (GitHub, GitLab, Bitbucket, Perforce) are indexed so the Agent retrieves real components, tokens and past pages, with Jira tickets as context where connected. Ask what already exists before building; a retrieved component is a lead to read, not proof it fits the brief. If a component "does not exist" to the Agent, check whether its repository is connected and indexed before concluding anything.
6. **Deployment decides what leaves the network.** Secure SaaS, or Enterprise VPC (GCP/AWS/Azure), on-premises, or fully air-gapped Kubernetes you operate — GPU capacity included for the embedding index. Provenance checks call an attribution endpoint unless the attribution database is installed on-premises; locked-down networks must allow or replace that call. Settle deployment and endpoint questions with the platform team before promising a client a delivery date.
7. **Provenance is a licence filter, not a design licence.** Tabnine checks generated chat code against public GitHub and flags matches with source and licence; censorship settings can force a rewrite of non-permissive matches. That protects code reuse. It says nothing about copying a site's layout, colours or copy — step 3's mechanism-not-look rule still applies, and strict copyleft policies still run their own scanning.
8. **Cost is seats plus consumption — verify, do not quote from memory.** The last public list (captured September 2026) was Code Assistant $39 and Agentic Platform $59 per user per month on annual terms, Tabnine-provided model use billed at provider cost plus a handling fee, headless agents priced separately; since late September 2026 the pricing page redirects to a Tricentis contact form and no price is published. Budget conversations go to sales in writing; inside a session, precise context — exact files, a screenshot, numbers in the brief — is the cost control you actually own.
9. **Know which CLI you are scripting.** The legacy Tabnine CLI (Plan Mode, checkpoints, hooks, sandboxing, sub-agents) stopped active development at 6.6, receives critical updates only through 2026-12-31, and is then fully deprecated. Its replacement installs a managed OpenCode under `~/.tabnine/opencode`, launches as `tabnine` (the old CLI becomes `tabnine-legacy`), signs in by browser or personal access token (`TABNINE_TOKEN` for scripts and CI), and locks the provider to Tabnine while reading your existing OpenCode config. New design automation targets the OpenCode distribution; legacy scripts migrate before the deadline, not after.
10. **One section per turn with a human; parallel work for variants.** Build hero, check it, then proof, then services — diff read before the next section starts. Variants live in separate folders or branches, compared in the browser, loser deleted. Parallel agents editing the same files collide.
11. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. Guidelines govern, the Context Engine retrieves, provenance filters — none of them know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. Name the category and the borrowed mechanisms in the design guideline or the task instruction, so the next session inherits the choice instead of re-rolling it. Ask the Context Engine what already exists first — the component that matches the mechanism may already be in a connected repo, styled and tested.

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

- **Custom properties for tokens:** colours, type sizes and spacing live in CSS custom properties (`--color-accent`, `--space-4`) on `:root`, named in the design guideline so every session reuses them. One edit updates the whole site; hard-coded values are how designs drift — and a Context Engine will happily retrieve ten drifted copies.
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

- **Components, not copies:** retrieve before you build — ask the Context Engine or Chat for the existing button, card and nav, read them, and extend them. Editing the component updates every instance; a near-copy retrieved from another repository is drift with good search ranking. Keep variant axes orthogonal — type, size, state.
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

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet. Record the direction in the guideline so no session flips it.
- **Check three widths:** 390px, 768px, 1440px — in a real browser. An Agent summary, a Chat answer or a browser MCP screenshot does not replace looking at the page yourself. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Review the diff, not the summary:** walk an Agent or headless change against the actual files and the built page; a claim in a summary is a lead to check, not a result. Check provenance flags before merge, then commit guidelines, skill, MCP config and code together.
- **Staging first:** look at it on a real phone and a real desktop. Commit before any Agent run you cannot afford to lose.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Tabnine notes

- **Guideline, skill, coaching, MCP, governance — five different jobs.** A guideline in `.tabnine/guidelines/` is always-on law; a skill is a procedure loaded when its description matches: this file. Coaching Guidelines encode review standards. MCP servers provide tools under an admin allow-list. Governance — models, tools, quotas, org guidelines — is set in the Admin Console and overrides local files. Putting this procedure in a guideline taxes every session; putting always-on law only in a skill means it applies only when the skill loads.
- **Know which Tabnine your guide describes.** Current: Tricentis-owned (announced 2026-07-30), IDE Agent/Chat/completions, guidelines plus Coaching Guidelines, skills in `.tabnine/skills/`, Context Engine, provenance checks, private or air-gapped deployment, no published price, legacy CLI ending 2026-12-31 with an OpenCode-based replacement. Older guides describe a free Basic tier, Tabnine Dev or Pro self-serve plans, autocomplete as the whole product, or the legacy CLI as the terminal future — superseded. Treat model lists, prices and version details in any guide as a dated snapshot and check docs.tabnine.com.
- **The IDE Agent ignores `AGENTS.md`.** A root `AGENTS.md` or `CLAUDE.md` sitting unreferenced has zero effect on IDE Agent behaviour; mirror the relevant sections into `.tabnine/guidelines/` and note the sync duty in both files. The OpenCode-based terminal reads OpenCode configuration, which is a different path to the same rules — do not assume one surface proves the other.
- **Privacy follows the model and the deployment.** No-train-no-retain and ephemeral processing cover Tabnine models; third-party chat models may differ, private fine-tuned models stay on your setup, and telemetry exists even when code does not leave. A regulated client's design work starts with the admin's model allow-list and the deployment answer, not with a prompt.
- **Install:** add the Tabnine extension in VS Code, the JetBrains plugin, the Eclipse plugin, or the Visual Studio extension, then sign in with your organisation account; for the terminal, install the Tabnine plugin for OpenCode and launch it with `tabnine`. Copy this folder to `<project>/.tabnine/skills/tabnine-design/` (or `~/.tabnine/skills/`), or clone the collection with `git clone https://github.com/nasirnaseer3737/muse-top-skills` and copy `skills/tabnine-design/` into place. Add a short `.tabnine/guidelines/design.md` with your tokens and brief, start a fresh Agent session, then ask for a design.
- **One file first:** for multi-file work, build one file/section first and verify it before the rest.

## Do not

- Do not copy another site's layout, colours, fonts or copy as seen — take the mechanism, restyle it.
- Do not use lorem ipsum or placeholder copy in a delivered design; write real, short copy or say what copy is still needed.
- Do not use placeholder text as a substitute for real content in guidelines, briefs or ticket instructions either — an unattended agent ships what it was given.
- Do not add a section, colour, font or animation because it looks impressive — every element must serve the one action.
- Do not ship a site you have not looked at in a real browser at mobile width.
- Do not build components with hard-coded values — every visual property binds to a CSS custom property, or the site will drift.
- Do not build a near-copy of a component the Context Engine already holds — retrieve, read and extend the original.
- Do not ship a half-built content structure — define fields, add three real items, check the list and single-item page, then publish.
- Do not use a library or framework for something plain CSS and a few lines of JavaScript already do — it hides behaviour and adds weight.
- Do not mix mobile-first and desktop-first breakpoints in one stylesheet — pick one direction and keep it.
- Do not hand the Agent or a headless run a brief without the one action, register and numbers — unattended agents cannot ask what the page is for.
- Do not treat an Agent summary or a provenance pass as verification — read the diff and look at the page.
- Do not stuff this procedure into a guideline — guidelines load every session and org guidelines override yours anyway.
- Do not assume `AGENTS.md` or `CLAUDE.md` reaches the IDE Agent — mirror design law into `.tabnine/guidelines/`.
- Do not script new automation against the legacy CLI — it is deprecated after 2026-12-31; target the OpenCode distribution.
- Do not put literal secrets in a committed `.tabnine/mcp_servers.json` — reference environment variables and keep values out of git.
- Do not quote a Tabnine price from memory — no price is published since the Tricentis acquisition; sales confirms in writing.
- Do not keep two disagreeing instruction sets — pick the guideline as Tabnine's source of truth and keep mirrors thin and synced.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/tabnine-workflow.md` — ownership and pricing status, deployment and privacy, IDE surfaces and supported editors, guidelines and Coaching Guidelines with Admin Console precedence, skills, MCP config and governance, Context Engine, provenance, models, the legacy CLI end-of-life and OpenCode replacement, and the migration table from older Tabnine guides.
