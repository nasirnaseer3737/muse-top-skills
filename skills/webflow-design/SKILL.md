---
name: webflow-design
description: Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Webflow workflow (visual CSS: classes and combo classes, flexbox and grid, desktop-first breakpoint cascade, components with properties and slots, CMS collections, GSAP-powered interactions, Webflow AI, page branching and publish). Use when the user asks to design, redesign or improve a website or landing page in Webflow, or asks for a Webflow site, a component, a CMS collection, or a publish-ready page in Webflow.
license: MIT
compatibility: Agent Skills standard — works in Webflow (Designer, Webflow AI, MCP server, AI agents like Claude and Cursor), Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), AntiGravity (.agents/skills), Codex and other agents that read SKILL.md.
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); webflow.com homepage + Webflow 2026 reviews (breakpoint cascade, GSAP interactions, Webflow AI, MCP, page branching, Shared Libraries) + Webflow breakpoint model (Desktop base, max-width 991/767/478 down, min-width 1280/1440/1920 up), verified 2026-12-07
---

# Webflow Design

Design a website the way the best sites on the internet do it — inside Webflow, where the design IS the production site: the Designer writes real, clean HTML, CSS and JavaScript as you place elements, and hosting, CMS, SEO and analytics are already there. The goal is not a pretty mockup, it is a live, fast, responsive site a visitor can act on the moment you hit Publish.

## When to use

- The user asks for a website, landing page, or page redesign in Webflow.
- The user asks for a Webflow site, template, or component built in Webflow.
- The user asks for a blog, portfolio, or collection-driven site (Webflow CMS).
- The user asks to review or improve an existing Webflow site.
- The user asks for motion, scroll effects, or interactions on a live site.

## When NOT to use

- The user only wants code fixed or copy written with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).

## Workflow

Follow the steps in order. Do not skip verification (step 11).

### 1. Brief first — 4 questions, answered from the request

Before touching the Designer, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. Start from a template or a blank — never from a vague prompt

Webflow's template marketplace and its AI site builder are both starting points, not finishes (see `references/webflow-workflow.md`):

1. **One bounded build** — build one page or one section at a time with clear content, hierarchy, constraints and reference styles. Never ask for a whole site in one vague prompt. Webflow AI can generate a full site from a brief or a new section from the site's existing design system — use it for the first draft, then refine by hand.
2. **Refine in the Designer** — adjust classes, components, breakpoints and interactions yourself until it feels like yours. Every AI change stays visible and editable; nothing the AI makes is locked.
3. **Branch before a risky change** — a redesign or a CMS migration goes on a page branch first, then merges back. The live site never carries an unreviewed experiment.
4. **Keep judgment human** — register, hierarchy, copy and the one action are yours. The AI is fast at layout; it is not good at deciding what the page is for.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity.

Webflow's own template marketplace is a second source: start from a polished template in the client's category and rebuild its structure in the client's identity — never ship a template with its demo copy still in it.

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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section inside a Section element with a Container (max-width 1200–1280px) so the layout holds at every breakpoint.

### 5. Layout — the box model, classes, flexbox and grid

Webflow is a visual CSS editor: every choice in the Style panel becomes a selector and declarations in the site's stylesheet. Build with that in mind (see `references/webflow-workflow.md`):

- **Classes first:** style with classes, never with inline styles on single elements. A class named `Button Primary` reused everywhere beats ten one-off buttons. Combo classes (`Button Primary` + `Large`) carry only the differences.
- **Box model:** every element is content → padding → border → margin, with `box-sizing: border-box` globally. Set widths in relative units where they should flex (%, rem, vw) and pixels where they must not.
- **Flexbox for flow:** nav links, card rows, form fields, a hero's headline + line + button. Set direction, gap, alignment and wrap on the parent, never nudge children with pixel offsets.
- **Grid for repeated content:** service cards, portfolio index, pricing row — shared tracks, gaps and minimum column widths on the parent. One deliberate grid break per page, not five.
- **Spacing:** one base unit, 4px or 8px, and never deviate. Section padding 80–120px desktop, 48–64px mobile. Bind spacing, colours and type to variables so one change updates the whole site.
- **Hierarchy:** one dominant element per screen. The eye must land on the headline first, the CTA second, everything else after.
- **Scannable:** short paragraphs (2–3 lines), real subheads, bullets for lists. Nobody reads a wall of text; everybody scans it.

### 6. Typography — type does the work

Typography is the single biggest differentiator between a good page and a great one.

- **Families:** at most two — one display face for headings, one for body/UI. One neo-grotesk (Inter, Neue Montreal, Suisse, Sora, Manrope) can carry almost everything; add ONE contrasting voice only if the register earns it: a high-contrast serif for editorial, or a mono for data/labels.
- **Scale:** pick a ratio and keep it — 1.25, 1.333, 1.5 or 1.618. Example scale (8px base): display 96–160px hero, H1 64–80px, H2 40–48px, H3 24–32px, body 16–18px, small/labels 12–14px.
- **Classes for type:** every size in the scale is a class (`Heading 1`, `Body Large`) bound to type variables, so a size change is one edit, not a hundred.
- **Display type:** large and confident — hero headlines 64px and up on desktop, tracking −0.02em to −0.05em, line-height 0.85–1.05.
- **Body text:** line-height 1.5–1.7, max 65–75 characters per line. Never set body text below 16px.
- **Labels:** small caps or mono at 11–13px for eyebrows, nav, captions — the "small and confident" UI text that award sites use in the corners.
- **Never:** more than two families, all-caps body text, letter-spacing tweaks without a deliberate reason, or a system font for display headings.

### 7. Colour — commit, don't decorate

- **Rule:** 60% dominant (usually a neutral — white, off-white, near-black), 30% secondary, 10% one accent. One accent colour, used for the CTA and nothing else that competes with it.
- **Source of colour:** monochrome plus imagery is a complete palette. Or commit to ONE bold field colour (a deep red, an acid green) and let everything else stay quiet. Half-committed colour — pale gradients everywhere — reads as generic AI output.
- **Variables:** hold colours, typography and spacing in Webflow variables so one change updates the whole site. Classes use variables, never hard-coded values.
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify with `scripts/check-contrast.py` before calling the design done — it checks the same pairs the visitor will see live.
- **Never:** flat rainbow linear gradients, pure #000 on pure #fff for long body text (use #111 on #fafafa or similar), or more than one accent colour fighting the CTA.

### 8. Components — one component, every state

- **Components, not copies:** build a component once (nav, button, card, footer) and use instances everywhere. Editing the component updates every instance. A component with thirty variants is a maintenance bomb; keep the axes orthogonal — type, size, state.
- **Component properties and slots:** values passed into instances so text, images and links move between instances — the nearest thing to component props. A card swaps in any button without knowing which one.
- **Variants:** alternate appearances of one component — a button with Primary, Secondary and Outline variants; a card with Default and Featured; a nav with Desktop and Mobile. Keep the primary variant the most-used state, not the fanciest.
- **Hover and press states:** every primary CTA gets a hover state (fill flood, scale 1.02, or arrow slide) and a press state. A button that does nothing on hover feels dead.
- **Naming:** purpose-based — `Button/Primary`, `Card/Service` — never `Button/Blue` or `BigCard`.
- **Buttons:** one primary style (solid accent, white text, 12–16px padding, 8px radius unless the register says sharp), one ghost/secondary. The primary button appears once per section at most.
- **Cards:** quiet borders or soft shadow — pick one, never both. Same radius, same padding, same image ratio across all cards.
- **Images:** real photography or real product shots beat stock. Every image gets an `alt` text that says what is in it. One image ratio per section.
- **Social proof:** a face, a name, a company, one sentence. Anonymous quotes with no source are decoration, not proof.
- **Forms:** ask for the fewest fields that complete the job. Every extra field costs conversions.
- **Custom code last:** use classes, components and interactions first; reach for an embed or custom code only when the visual tools genuinely cannot do it, and test it on the published site, not from the Designer alone.

### 9. Motion — one effect per scroll, and it must earn its place

Webflow's interactions run on GSAP: build them visually in the Interactions panel, with triggers and a timeline — no code needed (see `references/webflow-workflow.md`).

- **Triggers:** page load, scroll into view, mouse click, mouse hover, mouse move, scroll position. Pick the trigger that matches the moment, not the flashiest one.
- **Rules:** one motion idea per section, never three. Hero: one entrance (fade + slight rise, 0.6–0.8s). Scroll: stagger cards by 60–90ms, never all at once. The CTA never animates in late — it must be visible the moment the section appears.
- **Tailor to breakpoints:** an interaction can behave differently per breakpoint — a hover effect that works on desktop does nothing on a phone, so give touch users the same information without the hover.
- **Respect motion:** keep every effect subtle enough that the page still reads with motion off, and adapt designs for reduced motion. A visitor who disables motion must still get the whole page.
- **Never:** parallax on body text, infinite loops on the hero, or an animation that delays the one action.

### 10. CMS — content that repeats becomes a collection

If the same kind of content appears more than twice (blog posts, team members, services, case studies, products), it is a CMS collection, not copy-pasted sections:

- **Collections** group related content; **fields** define the text, images, dates, links and references every item holds; each **item** gets a **slug** for its URL.
- **Collection List** shows several items (index, grid, featured section); a **Collection Template page** is one reusable layout that shows each item in full.
- **Plan reality:** count collections and items early — the free Starter plan has no CMS at all, Basic ($15/month billed yearly) has no CMS either, and Premium ($25/month billed yearly) adds the CMS with 40 collections and 20,000 items. Check current prices at webflow.com before promising a structure.
- **Connect design to content:** bind the Collection List and Template page to the same components as the static sections, so a new item looks right with no extra design work.
- **Webflow AI for bulk content:** the AI Assistant can generate CMS items in bulk and write alt text, meta titles, meta descriptions and schema from the site's existing content — use it for the first draft, then check every item by hand before publishing.

### 11. Responsive + accessibility + publish — never call it done from the Designer alone

- **Breakpoints are a desktop-first cascade:** Desktop is the base (992px and above, no media query) — styles set there flow down to Tablet (991px and below), Mobile landscape (767px) and Mobile portrait (478px), each a `max-width` query; optional larger breakpoints (1280, 1440, 1920) are `min-width` queries going up. A change on Desktop flows down unless a smaller breakpoint overrides it — so design Desktop first and override only what needs to change. Never copy Framer's minimum-width breakpoint numbers blindly.
- **Check three widths:** 390px, 768px, 1440px. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping. Check the override indicators in the Style panel at each breakpoint — a property that looks right on Desktop can carry a stale override below it.
- **Accessibility:** semantic heading order (one H1), real HTML tags on elements (use the tag settings, not divs for everything), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast with `scripts/check-contrast.py` for every text/background pair.
- **SEO + AEO before publish:** every page gets a real title and meta description, Open Graph image, and a slug that reads like the page. Add schema markup, a sitemap and 301 redirects when a slug changes. Webflow AEO tracks how AI systems crawl and cite the site — fill the fields in, do not leave the defaults.
- **Staging and versions:** publish to the `webflow.io` staging domain first and look at it on a real phone and a real desktop. Every publish creates a version — the site keeps its history, and page branching lets a redesign merge back only when approved.
- **Verify visually:** read the hero out loud — if the promise is unclear in one breath, rewrite it. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Webflow notes

- **The Designer writes real CSS:** what you build maps to clean, semantic HTML/CSS/JS — layer structure and HTML tags affect SEO and accessibility exactly like hand-written code. Name classes like code, order elements like the document.
- **Work in Webflow, not in chat:** build the site in the Designer (pages, classes, components, CMS). Describe decisions in words; never paste a whole page as text and call it a design.
- **MCP for external agents:** connect Claude, Cursor or Copilot to Webflow through its MCP server — build on-brand content, work with site data and manage the site from the tools already in use, then review every change in the Designer before publishing.
- **One section per pass:** build one section at a time (hero, then proof, then services). Small passes keep the design coherent; a whole-page build in one pass drifts.
- **Invoke:** the agent picks this skill up from its description when the user asks for Webflow design work. Install the folder at `<project>/.claude/skills/webflow-design/`, `<project>/.cursor/skills/webflow-design/`, or any agent's skills folder.
- **One file first:** for multi-file work, build one file/section first and verify it before the rest.

## Do not

- Do not copy another site's layout, colours, fonts or copy as seen — take the mechanism, restyle it.
- Do not use lorem ipsum or placeholder copy in a delivered design; write real, short copy or say what copy is still needed.
- Do not add a section, colour, font or animation because it looks impressive — every element must serve the one action.
- Do not ship a site you have not looked at on the staging domain at mobile width.
- Do not build components with hard-coded values — every visual property binds to a variable, or the site will drift.
- Do not publish a half-built CMS — define fields, add three real items, check the list and template page, then publish.
- Do not use custom code for something a class, a component or an interaction already does — it hides behaviour from the Designer.
- Do not style on a small breakpoint first — Desktop is the base, and a change there flows down; a change made on Mobile portrait stays local and can quietly contradict the design above it.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/webflow-workflow.md` — Webflow Designer and AI workflow, classes and combo classes, flexbox and grid, the desktop-first breakpoint cascade, components with properties and slots, GSAP-powered interactions, CMS collections, page branching, publishing and staging, and what webflow.com itself teaches about product design.
