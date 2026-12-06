---
name: framer-design
description: Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Framer workflow (canvas-native design agent, stacks and grids, components with variants, breakpoints, appear effects, CMS collections, and one-click publish with hosting, SEO and analytics built in). Use when the user asks to design, redesign or improve a website or landing page in Framer, or asks for a Framer site, a component, a CMS collection, or a publish-ready page in Framer.
license: MIT
compatibility: Agent Skills standard — works in Framer (canvas-native Agents, MCP at mcp.framer.com, external agents), Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), AntiGravity (.agents/skills), Codex and other agents that read SKILL.md.
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); framer.com homepage + Framer 3.0 (Agents, Branching, MCP) + Framer Academy vocabulary (stacks, variants, overrides, breakpoints, CMS), verified 2026-12-06
---

# Framer Design

Design a website the way the best sites on the internet do it — inside Framer, where the design IS the website: no handoff, no rebuild, no "the developer will do it later". What you arrange on the canvas becomes the published page, with hosting, CMS, SEO and analytics already there. The goal is not a pretty mockup, it is a live, fast, responsive site a visitor can act on the moment you hit Publish.

## When to use

- The user asks for a website, landing page, or page redesign in Framer.
- The user asks for a Framer site, template, or component built in Framer.
- The user asks for a blog, portfolio, or collection-driven site (Framer CMS).
- The user asks to review or improve an existing Framer site.
- The user asks for motion, scroll effects, or interactions on a live site.

## When NOT to use

- The user only wants code fixed or copy written with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).

## Workflow

Follow the steps in order. Do not skip verification (step 10).

### 1. Brief first — 4 questions, answered from the request

Before touching the canvas, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. Start with the agent, refine on the canvas — never the other way round

Framer's own homepage states the workflow: "Start with the agent… Refine on the canvas. Everything stays editable." Use it that way (see `references/framer-workflow.md`):

1. **One bounded agent pass** — give the design agent one page or one section with clear content, hierarchy, constraints and reference styles. Never ask for a whole site in one vague prompt. The agent builds layouts, sections and components in seconds, directly on the canvas.
2. **Refine by hand** — adjust type, components, breakpoints and effects yourself until it feels like yours. Every agent change stays visible and editable; nothing the agent makes is locked.
3. **Branch before a risky change** — a redesign, a generated-code experiment, or a CMS migration goes on a branch first, then merges back. The live site never carries an unreviewed experiment.
4. **Keep judgment human** — register, hierarchy, copy and the one action are yours. The agent is fast at layout; it is not good at deciding what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity.

Framer's own template marketplace is a second source: start from a polished template in the client's category (Portfolio, SaaS, Agency, Ecommerce, and more) and rebuild its structure in the client's identity — never ship a template with its demo copy still in it.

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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section as one stack so it flexes when copy changes length.

### 5. Layout — stacks before decoration

- **Grid:** 12-column desktop grid, content max-width 1200–1280px, side padding 24px (16px on mobile). Break the grid only after mastering it — one deliberate break per page, not five.
- **Stacks are the layout:** a Stack is a Frame with Stack layout — children in a row or column with gap, padding, alignment and distribution, like Figma auto layout or a flex container. Use Stacks for anything that should flow; use a plain Frame (absolute positioning) only for deliberate overlap or precise placement.
- **Grids for repeated content:** use a Grid layout for card rows and galleries — rows and columns share tracks, with gaps and minimum column widths set on the parent.
- **Breakpoints are minimum-width:** the width shown for a breakpoint is the minimum viewport where that layout becomes active — the opposite of Webflow's max-width logic. Design the primary (desktop) breakpoint first; each smaller breakpoint overrides only what it needs. Never copy Webflow breakpoint numbers blindly.
- **Spacing:** one base unit, 4px or 8px, and never deviate. Section padding 80–120px desktop, 48–64px mobile. Related items sit close; unrelated sections breathe. Bind gaps and padding to variables, never typed numbers.
- **Hierarchy:** one dominant element per screen. The eye must land on the headline first, the CTA second, everything else after.
- **Scannable:** short paragraphs (2–3 lines), real subheads, bullets for lists. Nobody reads a wall of text; everybody scans it.

### 6. Typography — type does the work

Typography is the single biggest differentiator between a good page and a great one.

- **Families:** at most two — one display face for headings, one for body/UI. One neo-grotesk (Inter, Neue Montreal, Suisse, Sora, Manrope) can carry almost everything; add ONE contrasting voice only if the register earns it: a high-contrast serif for editorial, or a mono for data/labels.
- **Scale:** pick a ratio and keep it — 1.25, 1.333, 1.5 or 1.618. Example scale (8px base): display 96–160px hero, H1 64–80px, H2 40–48px, H3 24–32px, body 16–18px, small/labels 12–14px.
- **Text styles:** save every size in the scale as a text style bound to the type variables, so a size change is one edit, not a hundred.
- **Display type:** large and confident — hero headlines 64px and up on desktop, tracking −0.02em to −0.05em, line-height 0.85–1.05.
- **Body text:** line-height 1.5–1.7, max 65–75 characters per line. Never set body text below 16px.
- **Labels:** small caps or mono at 11–13px for eyebrows, nav, captions — the "small and confident" UI text that award sites use in the corners.
- **Never:** more than two families, all-caps body text, letter-spacing tweaks without a deliberate reason, or a system font for display headings.

### 7. Colour — commit, don't decorate

- **Rule:** 60% dominant (usually a neutral — white, off-white, near-black), 30% secondary, 10% one accent. One accent colour, used for the CTA and nothing else that competes with it.
- **Source of colour:** monochrome plus imagery is a complete palette. Or commit to ONE bold field colour (a deep red, an acid green) and let everything else stay quiet. Half-committed colour — pale gradients everywhere — reads as generic AI output.
- **Variables:** hold colours, typography and spacing in variables so one change updates the whole site. Components use variables, never hard-coded values.
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify with `scripts/check-contrast.py` before calling the design done — it checks the same pairs the visitor will see live.
- **Never:** flat rainbow linear gradients, pure #000 on pure #fff for long body text (use #111 on #fafafa or similar), or more than one accent colour fighting the CTA.

### 8. Components — one component, every state

- **Variants, not duplicates:** a button with Primary, Secondary and Outline variants; a card with Default and Featured; a nav with Desktop and Mobile. Variants are alternate appearances of one component — the non-primary variant stores only its differences from the primary variant as overrides (shown in purple, resettable). A component with thirty variants is a maintenance bomb; keep the axes orthogonal — type, size, state.
- **Component variables:** values passed into instances so text and images move between variants — a card swaps in any button without knowing which one.
- **Hover and press states:** branch from a variant; Framer animates them in Preview. A button that does nothing on hover feels dead — give the primary CTA a hover state (fill flood, scale 1.02, or arrow slide) and a press state.
- **Naming:** purpose-based — `Button/Primary`, `Card/Service` — never `Button/Blue` or `BigCard`.
- **Buttons:** one primary style (solid accent, white text, 12–16px padding, 8px radius unless the register says sharp), one ghost/secondary. The primary button appears once per section at most.
- **Cards:** quiet borders or soft shadow — pick one, never both. Same radius, same padding, same image ratio across all cards.
- **Images:** real photography or real product shots beat stock. Every image gets an `alt` text that says what is in it. One image ratio per section.
- **Social proof:** a face, a name, a company, one sentence. Anonymous quotes with no source are decoration, not proof.
- **Forms:** ask for the fewest fields that complete the job. Every extra field costs conversions.
- **Code overrides last:** a code override is a small React function attached to a layer — it only runs in preview and on the live site, never on the canvas. Use variants and effects first; reach for a code override only when the visual tools genuinely cannot do it, and test it in preview, not on the canvas.

### 9. Motion — one effect per scroll, and it must earn its place

- **Appear effects:** animate a layer from a starting state to its design when it first becomes visible — presets Fade, Scale, Flip, Slide In. Triggers: On Appear, On Scroll (by direction), Layer in View, Section in View.
- **Transitions:** Spring is the default — use it, and keep the spring gentle (stiffness low enough that the motion settles, not bounces). Easing curves are available for fades.
- **Rules:** one motion idea per section, never three. Hero: one entrance (fade + slight rise, 0.6–0.8s). Scroll: stagger cards by 60–90ms, never all at once. The CTA never animates in late — it must be visible the moment the section appears.
- **Respect motion:** keep every effect subtle enough that the page still reads with motion off. A visitor who disables motion must still get the whole page.
- **Never:** parallax on body text, infinite loops on the hero, or an animation that delays the one action.

### 10. CMS — content that repeats becomes a collection

If the same kind of content appears more than twice (blog posts, team members, services, case studies, products), it is a CMS collection, not copy-pasted sections:

- **Collections** group related content; **fields** define the text, images, dates and links every item holds; each **item** gets a **slug** for its URL.
- **Collection list** shows several items (index, grid, featured section); a **detail page** is one reusable layout that shows each item in full.
- **Plan reality:** count collections early — Basic allows 2 collections, so posts plus categories already uses the whole allowance; Pro allows 10. The Free plan cannot use a custom domain. Check current limits at framer.com before promising a structure.
- **Connect design to content:** bind the collection list and detail page to the same components as the static sections, so a new item looks right with no extra design work.
- **CMS agent:** the CMS agent sets up, organises and updates the whole CMS and connects it to the canvas — use it for bulk content work, then check the result on the canvas before publishing.

### 11. Responsive + accessibility + publish — never call it done from the canvas alone

- **Breakpoints at three widths:** 390px, 768px, 1440px. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping. Check every breakpoint in Preview — the canvas shows one width at a time, the visitor sees all of them.
- **Accessibility:** semantic heading order (one H1 — layer structure IS the markup, so a badly ordered layer tree is bad SEO), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Framer ships hosting, SEO and analytics with the site — fill them in, do not leave the defaults.
- **Staging for big changes:** every publish creates a version; with staging (Pro) the custom domain can stay on a chosen version while the base domain shows the latest. Use it for redesigns.
- **Verify visually:** publish to the staging/preview link and look at it on a real phone and a real desktop. Read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Framer notes

- **The canvas is the product:** what you arrange becomes the published markup — layer structure affects SEO and accessibility exactly like hand-written code. Name layers like code, order them like the document.
- **Work in Framer, not in chat:** build the site on the canvas (pages, stacks, components, CMS). Describe decisions in words; never paste a whole page as text and call it a design.
- **MCP for external agents:** connect Claude, Codex or Cursor to Framer at `https://mcp.framer.com/mcp` — update copy, import CMS content, and work on the site from the tools already in use, then review changes on the canvas before publishing.
- **One section per pass:** build one section at a time (hero, then proof, then services). Small passes keep the design coherent; a whole-page build in one pass drifts.
- **Invoke:** the agent picks this skill up from its description when the user asks for Framer design work. Install the folder at `<project>/.claude/skills/framer-design/`, `<project>/.cursor/skills/framer-design/`, or any agent's skills folder.
- **One file first:** for multi-file work, build one file/section first and verify it before the rest.

## Do not

- Do not copy another site's layout, colours, fonts or copy as seen — take the mechanism, restyle it.
- Do not use lorem ipsum or placeholder copy in a delivered design; write real, short copy or say what copy is still needed.
- Do not add a section, colour, font or animation because it looks impressive — every element must serve the one action.
- Do not ship a site you have not looked at in Preview at mobile width.
- Do not build components with hard-coded values — every visual property binds to a variable, or the site will drift.
- Do not publish a half-built CMS — define fields, add three real items, check the list and detail page, then publish.
- Do not use a code override for something a variant or an effect already does — it hides behaviour from the canvas.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/framer-workflow.md` — Framer canvas and agent workflow, stacks and grids, components and variants, breakpoints (minimum-width logic), appear effects, CMS collections, publishing, staging, and what framer.com itself teaches about product design.
