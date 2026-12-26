---
name: cody-design
description: "Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Sourcegraph Cody workflow (chat and Edit modes in VS Code and JetBrains, @-mention and agentic context across repositories, Prompt Library prompts instead of native skills, local MCP tools, context filters, BYOK model configuration — and the 31 January 2027 end of life, with export and migration to Deep Search, the Sourcegraph MCP server or another agent). Use when the user asks to design, redesign or improve a website or landing page in Cody, or asks for a Cody prompt, context or migration setup."
license: MIT
compatibility: "Agent Skills standard — Cody has no confirmed native SKILL.md discovery, so in Cody this loads via a Prompt Library prompt or an @-mention of this file; the same folder auto-loads in Claude Code, Cursor, Codex, Amp and other agents that read SKILL.md. Cody itself is Enterprise-only and reaches end of life 2027-01-31."
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: "Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); Cody workflow verified 2026-12-26 — Sourcegraph announced 2026-11-09 that Cody reaches end of life 2027-01-31 for every tier, Free and Pro withdrawn 2025-07-23 and Enterprise Starter removed the same day, Cody Web and Search Notebooks removed in Sourcegraph 7.0 Feb 2026, remaining surfaces VS Code and JetBrains extensions (full Quick Edit Alt+K and Chat Panel Edit), experimental Visual Studio inline edit, autocomplete, auto-edit, Prompt Library with core prompts and dynamic @ context, Cody CLI; context from default chips plus @-mentions of files, symbols, directories, repositories and URLs, agentic context fetching on by default via cody.agenticContext, Enterprise cody.contextFilters include/exclude with Prompts disabled under exclude rules, .cody/ignore sunset, local-only MCP Tools via cody.mcpServers behind the agentic-context-mcp-enabled flag, modelConfiguration with Sourcegraph models or BYOK, no confirmed native Agent Skills discovery and no published prompt export; migration to Deep Search and Code Finder, Sourcegraph MCP server for other agents, Agentic Batch Changes, Amp independent since Dec 2025 (Sourcegraph sunset post and Cody docs as read 2026-12-24 to 2026-12-26)"
---

# Cody Design

Design a website the way the best sites on the internet do it — inside Sourcegraph Cody, whose real asset was never the chat box but the index behind it: code search, symbols and usage patterns pulled from every connected repository into each answer. Cody gives you **Chat** for questions, **Quick Edit (Alt+K)** and **Chat Panel Edit mode** for changes, **autocomplete** and **auto-edit** while typing, and saved **Prompts** for repeatable work, in VS Code and JetBrains. One fact frames everything: **Cody reaches end of life on 31 January 2027** (announced 9 November 2026), it has been Enterprise-only since July 2025, and Deep Search plus the Sourcegraph MCP server are partial successors, not replacements. Design with Cody while the seat exists; keep every durable artefact in files you own.

**Pick the surface by blast radius.** Register, hierarchy and the one action are decided in Chat with a human reading the plan. One component or section changes through Quick Edit on a selection, diff lenses in view. A section build that needs a reasoning trail goes through Chat Panel Edit. Autocomplete finishes CSS you are already writing; auto-edit propagates a rename — neither designs a page.

**Loading this skill in Cody.** Cody has no confirmed native Agent Skills discovery — no skills folder that auto-loads `SKILL.md` by description. Its reusable-instruction mechanism is the **Prompt Library**: save a prompt carrying this procedure's spine (brief answers, register, token names, section order, verification checklist) with dynamic mentions for current file and repository, publish it to the team, and run it per page. For a one-off, `@`-mention this `SKILL.md` and `references/design-system.md` in chat. The same folder auto-loads natively in Claude Code, Cursor, Codex and Amp — which is where it lives after 31 January, so keep the folder in the repo, not only in the Prompt Library.

## When to use

- The user asks for a website, landing page, or page redesign while working in Cody (VS Code or JetBrains).
- The team needs a shared design prompt in the Prompt Library so every Cody session designs the same way.
- Existing components, tokens or past pages live in other repositories and Cody's cross-repo context is how you find them.
- The team is leaving Cody before 31 January 2027 and design prompts, context rules and this skill must move without loss.

## When NOT to use

- The user only wants copy written or code fixed with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).
- The user wants a visual canvas or a no-code builder — that design belongs in Figma, Framer or Webflow (see the matching skills).
- The change is a one-line tweak — dispatching Edit mode for a button colour wastes a review cycle; type it, or let autocomplete finish it.
- Anyone is evaluating Cody as a new long-term seat — there is nothing left to evaluate; say so plainly and point at the migration table.

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — four answers before Cody is asked to edit

Before touching a file, pin down four things, and write them where the session will read them (the design prompt or an `@`-mentioned brief file), not only in chat:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions. Cody treats a vague prompt like a new team member with no context — the brief is the context.

### 2. Set the bounds before the build — context, prompt, model, MCP, exit

1. **Check the context chips before trusting any answer.** Chat starts with open file + repository pre-filled; an empty chip means generally available context. `@`-mention the exact files, symbols, directories or repositories that hold the design system — mentioned files are prioritised while the repository is still searched. Local-repository mentions need the repository indexed (admins add projects; only supported code hosts index). If Cody says a component does not exist, check indexing and chips before concluding anything.
2. **Agentic context fetching is on by default** (`cody.agenticContext` disables it): a mini-agent fetches more context via search, MCP, OpenCtx and terminal before answering. Good for finding the real component; dangerous when it retrieves a near-copy from another repository and you clone drift. Retrieved code is a lead to read, not proof it fits.
3. **The design prompt is the always-on law — keep it short and shared.** One Prompt Library prompt per team: brief answers, token names, type scale, breakpoint direction, one-accent rule, verification checklist, with dynamic mentions (current file, current repository, open tabs) so it resolves per workspace. Publish it (drafts are invisible); tags are admin-created on Enterprise. Remember the trap: if admins define `exclude` context-filter rules, Prompts stop working in chat while plain chat still answers — a dead prompt is a policy signal, not a bug.
4. **Context filters bound what Cody may read.** Admins set `cody.contextFilters` include/exclude repository patterns in site configuration. Only-`include` restricts Cody to matching repositories; no filters means every repository is fair context. The experimental `.cody/ignore` file is sunset — do not rely on it. Filters are a context control, not a security boundary for the next tool.
5. **The model is an admin choice; privacy follows the routing.** `modelConfiguration` offers Sourcegraph-provided models via the Cody Gateway or bring-your-own-key routing straight to a provider, per namespace. At least one model must cover each feature (chat, edit, autocomplete, tools) or that feature breaks. Strongest allowed model for register, hierarchy and copy; fast model for autocomplete and mechanical edits. Which provider sees client code is settled with the admin before the first design chat.
6. **MCP in Cody is local tools only, off by default.** An admin enables `agentic-context-mcp-enabled`; each user configures local servers under `cody.mcpServers` (VS Code `settings.json`; JetBrains `cody_settings.json` with absolute command paths) or the MCP Settings UI, where individual tools can be disabled. Only the Tools capability is supported, invoked by agentic context fetching, never by `@`-mention. Design work needs one browser server (navigate + screenshot); every extra server taxes context. Secrets go in environment variables, never literal keys in shared settings. Do not confuse this with the **Sourcegraph MCP server**, which feeds Sourcegraph context to other agents after Cody.
7. **Plan the exit now, not in January.** No published export for saved prompts and context rules was found as of 24 December 2026 — copy team prompts out by hand into `AGENTS.md` (always-on law) and skill folders (procedures), and re-express context exclusions for Deep Search/MCP (`agents.contextFilters`, exclusion-only) plus the replacement tool's own exclusions. Deep Search does not work for BYOK customers, and the Sourcegraph MCP server needs an Enterprise plan, so the landing spot depends on how Cody was bought. The product UI may not warn you: neither the docs landing page nor the Marketplace listing mentioned the end date when checked 24 December.
8. **One section per edit, diff read before the next.** Quick Edit for a component, Chat Panel Edit for a section, Accept/Undo/Retry/Show Diff lenses reviewed each time. Variants live in separate folders or branches, compared in the browser, loser deleted.
9. **Keep judgment human.** Register, hierarchy, copy and the one action are yours. The index retrieves, agentic fetching assembles, filters bound — none of them know what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity. Name the category and the borrowed mechanisms in the design prompt or brief file, so the next session inherits the choice instead of re-rolling it. Ask Cody what already exists first — the component matching the mechanism may already sit in a connected repository, styled and tested.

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

- **Custom properties for tokens:** colours, type sizes and spacing live in CSS custom properties (`--color-accent`, `--space-4`) on `:root`, named in the design prompt so every session reuses them. One edit updates the whole site; hard-coded values are how designs drift — and cross-repo retrieval will happily surface ten drifted copies.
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

- **Components, not copies:** retrieve before you build — ask Chat or `@`-mention the repository that owns the button, card and nav, read them, and extend them. Editing the component updates every instance; a near-copy retrieved from another repository is drift with good search ranking. Keep variant axes orthogonal — type, size, state.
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

- **Breakpoints are a mobile-first or desktop-first choice — pick one and keep it:** mobile-first means base styles are the phone and `min-width` queries add up (640px, 768px, 1024px, 1280px); desktop-first means the base is the desktop and `max-width` queries go down. Never mix the two directions in one stylesheet. Record the direction in the design prompt so no session flips it.
- **Check three widths:** 390px, 768px, 1440px — in a real browser. A Chat answer, an Edit summary or an MCP screenshot does not replace looking at the page yourself. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic heading order (one H1), real HTML tags (not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes.
- **Review the diff, not the summary:** walk every Quick Edit / Chat Panel Edit change against the actual files and the built page; a claim in chat is a lead to check, not a result. Commit the brief, design prompt text and code together — the prompt copy in the repo is your January insurance.
- **Staging first:** look at it on a real phone and a real desktop. Commit before any edit session you cannot afford to lose.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Cody notes

- **Prompt, context, filter, MCP — four different jobs.** A Prompt Library prompt is the reusable procedure; `@`-mentions and agentic fetching assemble context per question; `cody.contextFilters` bound which repositories may be read; local MCP servers add tools under an admin feature flag. Putting always-on law only in chat history loses it next session; putting this whole procedure in a prompt nobody runs loses it too — publish the prompt, keep this folder in the repo.
- **Know which Cody your guide describes.** Current: Enterprise-only, end of life 31 January 2027, VS Code/JetBrains Edit modes, Prompt Library, agentic context, local MCP tools, BYOK or Gateway models. Older guides describe Free/Pro tiers, Cody Web, Search Notebooks, commands, or `.cody/ignore` — all superseded. Treat model lists and prices in any guide as a dated snapshot; check the instance configuration and Sourcegraph's docs.
- **Two MCPs, opposite directions.** MCP *in* Cody brings local tools into Cody's context fetching. The *Sourcegraph MCP server* brings Sourcegraph search and navigation into Claude Code, Cursor, Codex, Copilot, OpenCode or Amp — that is the post-Cody context path, and it needs an Enterprise plan. A migration plan that says only "MCP" will confuse both.
- **Amp is not the successor seat.** Amp spun out of Sourcegraph in December 2025, is unaffected by the sunset, and dropped tab completion (January 2026) and its editor extensions (March 2026). It is a fine agent (see amp-design); it does not refill Cody's autocomplete chair.
- **Install:** add the Cody extension in VS Code or the JetBrains plugin and sign in to your Enterprise instance — there is no self-serve signup to start today. Clone this collection with `git clone https://github.com/nasirnaseer3737/muse-top-skills`, `@`-mention `skills/cody-design/SKILL.md` in chat, save the design prompt to the Prompt Library, then ask for a design. Before 31 January 2027, copy that prompt and this folder into the replacement agent's native skill path.
- **One file first:** for multi-file work, build one file/section first and verify it before the rest.

## Do not

- Do not copy another site's layout, colours, fonts or copy as seen — take the mechanism, restyle it.
- Do not use lorem ipsum or placeholder copy in a delivered design; write real, short copy or say what copy is still needed.
- Do not use placeholder text as a substitute for real content in prompts or briefs either — Cody ships what it was given.
- Do not add a section, colour, font or animation because it looks impressive — every element must serve the one action.
- Do not ship a site you have not looked at in a real browser at mobile width.
- Do not build components with hard-coded values — every visual property binds to a CSS custom property, or the site will drift.
- Do not build a near-copy of a component Cody retrieved from another repository — retrieve, read and extend the original.
- Do not ship a half-built content structure — define fields, add three real items, check the list and single-item page, then publish.
- Do not use a library or framework for something plain CSS and a few lines of JavaScript already do — it hides behaviour and adds weight.
- Do not mix mobile-first and desktop-first breakpoints in one stylesheet — pick one direction and keep it.
- Do not hand Cody a brief without the one action, register and numbers — an empty context chip plus a vague prompt is a generic page.
- Do not treat a Chat summary or an agentic-context answer as verification — read the diff and look at the page.
- Do not build new team process on Cody in its final weeks — prompts, rules and skills live in files you own, exported before 31 January 2027.
- Do not assume a `.cody/skills` folder, `AGENTS.md` auto-read or `.cody/ignore` protects or instructs Cody — none is confirmed current behaviour; use the Prompt Library, `@`-mentions and context filters.
- Do not put literal secrets in shared `cody.mcpServers` settings — reference environment variables and keep values out of git.
- Do not quote a Cody price or promise a seat — Free/Pro ended July 2025 and the whole product ends 31 January 2027; the account team confirms in writing.
- Do not keep two disagreeing instruction sets — the repo copy of the design prompt is the source of truth; the Prompt Library entry mirrors it until the move.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/cody-workflow.md` — end-of-life status and dates, surfaces and edit modes, context chips and `@`-mentions, agentic context fetching, context filters and the sunset ignore file, Prompt Library instead of native skills, MCP inside Cody vs the Sourcegraph MCP server, models and BYOK, the migration table, and older guides to distrust.
