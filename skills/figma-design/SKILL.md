---
name: figma-design
description: Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with a Figma workflow (variables as design tokens, components with properties, auto layout, prototyping, and Dev Mode handoff to code). Use when the user asks to design, redesign or improve a website, landing page or UI in Figma, or asks for a design system, a component library, or a prototype in Figma.
license: MIT
compatibility: Agent Skills standard — works in Figma (Figma AI / agent workflows and design files), Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), AntiGravity (.agents/skills), Codex and other agents that read SKILL.md.
metadata:
  author: nasirnaseer3737
  version: 1.0.0
  studied: Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo); figma.com homepage + Figma design-system best practices 2026 + Figma Help Center auto layout guide, verified 2026-12-05
---

# Figma Design

Design a website the way the best sites on the internet do it — inside Figma, as a real design system first and a set of screens second, so the page that gets handed to developers is the page that gets shipped. Figma is where interface design happens (95% of the Fortune 500 uses it): the goal is not a pretty mockup, it is a file a developer can build from without guessing — tokens, components, auto layout, and a prototype that proves the flow.

## When to use

- The user asks for a website, landing page, or page redesign in Figma.
- The user asks for a design system, a component library, or design tokens in Figma.
- The user asks for a clickable prototype, a responsive layout, or a Dev Mode handoff.
- The user asks to review or improve an existing Figma file.

## When NOT to use

- The user only wants code fixed or copy written with no visual change.
- The user names a different tool explicitly (then follow their tool, keep this skill's checks).

## Workflow

Follow the steps in order. Do not skip verification (step 10).

### 1. Brief first — 4 questions, answered from the request

Before touching a frame, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. Tokens first — variables before components, components before screens

A Figma design system that survives a real team is built in this order, and skipping it is the single biggest source of rework (see `references/figma-workflow.md`):

1. **Primitives collection** — the raw palette and scales: `blue/600`, `grey/100`, `space/16`, `radius/8`. Hide these from publishing so designers do not apply them directly.
2. **Semantic collection** — role-based aliases pointing at primitives: `color/text/primary`, `color/surface/subtle`, `space/inset/m`. Components use only semantic variables. Scope each variable so a text colour shows only in the text picker and a spacing value only in gap/padding fields.
3. **Modes** — one mode per theme on the same variables: Light and Dark at minimum; add Brand or Density modes only when a real need exists. One button component then renders correctly in every theme with no extra variants.
4. **Code syntax** — add the CSS custom property name to every variable (for example `--color-text-primary`) so Dev Mode shows developers the exact token to use. Name variables the way the code names them: `category/role/variant` in Figma is `--category-role-variant` in CSS.

Every fill, stroke, text colour, radius, gap and padding in the file must reference a variable. A hard-coded hex value is a theme that will break the first time someone switches modes.

### 3. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Restyle all three in the client's type, colour and copy. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity.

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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut. Build each section as one auto layout frame so it flexes when copy changes length.

### 5. Layout — auto layout before decoration

- **Grid:** 12-column desktop grid, content max-width 1200–1280px, side padding 24px (16px on mobile). Break the grid only after mastering it — one deliberate break per page, not five.
- **Auto layout is the layout:** select layers and press Shift+A; choose vertical, horizontal or grid flow, then set gap and padding. A frame without auto layout is a static picture that breaks the moment copy changes.
- **Resizing — the one question:** what should decide the size? Content decides → **Hug contents** (buttons, tags, badges — as wide as their label). Parent decides → **Fill container** (inputs, card bodies, columns — stretch to the space given). Neither decides → **Fixed** (icons, avatars, logos, a set-size thumbnail). Set min/max width on Fill layers so a desktop form does not become a 1200px-wide button. Typing a number into width/height, or dragging an edge, silently switches that axis to Fixed — check it after every resize.
- **Spacing:** one base unit, 4px or 8px, and never deviate. Section padding 80–120px desktop, 48–64px mobile. Related items sit close; unrelated sections breathe. Bind gaps and padding to spacing variables, never typed numbers.
- **Hierarchy:** one dominant element per screen. The eye must land on the headline first, the CTA second, everything else after.
- **Frames, not sections, for screens:** auto layout only exists on frames, so a hero or a row of cards is a frame; use Figma sections only as labels that group screens on the canvas.
- **Scannable:** short paragraphs (2–3 lines), real subheads, bullets for lists. Nobody reads a wall of text; everybody scans it.

### 6. Typography — type does the work

Typography is the single biggest differentiator between a good page and a great one.

- **Families:** at most two — one display face for headings, one for body/UI. One neo-grotesk (Inter, Neue Montreal, Suisse, Sora, Manrope) can carry almost everything; add ONE contrasting voice only if the register earns it: a high-contrast serif for editorial, or a mono for data/labels.
- **Scale:** pick a ratio and keep it — 1.25, 1.333, 1.5 or 1.618. Example scale (8px base): display 96–160px hero, H1 64–80px, H2 40–48px, H3 24–32px, body 16–18px, small/labels 12–14px.
- **Text styles:** save every size in the scale as a text style bound to the type variables, so a size change is one edit, not a hundred. Use Auto width for labels that hug their words, Auto height for paragraphs that grow.
- **Display type:** large and confident — hero headlines 64px and up on desktop, tracking −0.02em to −0.05em, line-height 0.85–1.05.
- **Body text:** line-height 1.5–1.7, max 65–75 characters per line. Never set body text below 16px.
- **Labels:** small caps or mono at 11–13px for eyebrows, nav, captions — the "small and confident" UI text that award sites use in the corners.
- **Never:** more than two families, all-caps body text, letter-spacing tweaks without a deliberate reason, or a system font for display headings.

### 7. Colour — commit, don't decorate

- **Rule:** 60% dominant (usually a neutral — white, off-white, near-black), 30% secondary, 10% one accent. One accent colour, used for the CTA and nothing else that competes with it.
- **Source of colour:** monochrome plus imagery is a complete palette. Or commit to ONE bold field colour (a deep red, an acid green) and let everything else stay quiet. Half-committed colour — pale gradients everywhere — reads as generic AI output.
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify with `scripts/check-contrast.py` before calling the design done — it checks the same pairs the developer will ship.
- **Never:** flat rainbow linear gradients, pure #000 on pure #fff for long body text (use #111 on #fafafa or similar), or more than one accent colour fighting the CTA.
- **Dark mode:** if offered, it is a mode on the same variables, not a second design — switch the frame's mode and re-check every contrast pair. One click should re-theme the whole page; if it does not, a hard-coded value is hiding somewhere.

### 8. Components — one component, every state

- **Properties, not variants:** a component with thirty variants is a maintenance bomb. Use a small set of orthogonal properties — type, size, state, icon (boolean), content (instance swap for slots) — and variant properties only for axes that genuinely change layout or colour. A button needs one component, not twelve.
- **Auto layout + variables on every component:** without auto layout a component breaks the moment its label changes length; without variable bindings every fill is a hard-coded value waiting to diverge from the code.
- **Nested instances:** a card uses a button component without knowing which button — never redraw a button inside a card. Hidden auto layout frames let one component flex from compact to comfortable without a separate variant.
- **Naming:** purpose-based, slash-grouped — `UI/Button/Primary`, `UI/Card/Service` — never `Button/Blue` or `BigCard`. Figma groups slash names together in the instance menu, and the same names become the code's component names.
- **Library structure:** three levels, no more — Foundations library (variables, text/effect styles, icons), Components library (core components built only from foundation variables), Product files (screens and product-specific components consuming the libraries). Publish from a small number of library files with clear versioning; publishing a library needs a paid plan and a Full seat, so build the whole system first and publish once it is ready.
- **Buttons:** one primary style (solid accent, white text, 12–16px padding, 8px radius unless the register says sharp), one ghost/secondary. The primary button appears once per section at most.
- **Cards:** quiet borders or soft shadow — pick one, never both. Same radius, same padding, same image ratio across all cards.
- **Images:** real photography or real product shots beat stock. Every image gets an `alt` text that says what is in it. One image ratio per section.
- **Social proof:** a face, a name, a company, one sentence. Anonymous quotes with no source are decoration, not proof.
- **Forms:** ask for the fewest fields that complete the job. Every extra field costs conversions.

### 9. Prototype — prove the flow, don't describe it

- **One flow per prototype:** the visitor's path to the one action (hero → services → pricing → contact). Prototype the happy path first; edge cases get a second pass, not the first frame.
- **Interactions:** On click / On hover for buttons and links, Smart Animate for anything that moves between two frames — it animates matching layers, so keep layer names identical across frames or the animation breaks.
- **Variables in prototypes:** use boolean and string variables for real states (menu open/closed, a form field filled, a toggle on) instead of duplicating whole screens for each state.
- **Keep it honest:** a prototype that only shows static screens is a slide deck. If a button does nothing when clicked, either wire it or remove it before the review.

### 10. Responsive + accessibility + visual verification — never call it done from the canvas alone

- **Frames at three widths:** 390px, 768px, 1440px. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping. Auto layout + min/max widths are what make the 390px frame work — a frame that only looks right at 1440px is unfinished.
- **Accessibility:** semantic heading order (one H1), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action. Check contrast in both modes.
- **Dev Mode handoff:** before handing over, open Dev Mode and read the file the way a developer will — inspect values, check the code syntax on variables, add annotations where a value is a judgment call, and use Compare changes after a library update so the developer sees exactly what moved.
- **Verify visually:** present the prototype at 390px, 768px and 1440px and look at it. Read the hero out loud — if the promise is unclear in one breath, rewrite it. Run `python3 scripts/check-contrast.py <fg> <bg>` for every text/background pair. Check the generic-AI tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## Figma notes

- **File organisation:** one file per product area, with pages in this order — Cover, Foundations (variables + styles), Components (library), Screens (desktop + mobile frames), Prototype (flows). A file that mixes library components and product screens in one page is a file nobody can maintain.
- **Start from context:** Figma's own line is "start with design context, build with consistency" — the brief, the tokens and the template category are the context; screens come after, never before.
- **Figma AI:** use the built-in agent for mechanical work (add motion, document the system, apply feedback across instances) and keep judgment work — register, hierarchy, copy — human. Never let generated content ship unverified: it invents copy and picks generic layouts.
- **Work in the file, not in chat:** build the design in Figma (frames, components, variables). Describe decisions in words; never paste a whole page as text and call it a design.
- **One section per pass:** build one section at a time (hero, then proof, then services). Small passes keep the design coherent; a whole-page build in one pass drifts.
- **Invoke:** the agent picks this skill up from its description when the user asks for Figma design work. Install the folder at `<project>/.claude/skills/figma-design/`, `<project>/.cursor/skills/figma-design/`, or any agent's skills folder.
- **One file first:** for multi-file work, build one file/section first and verify it before the rest.

## Do not

- Do not copy another site's layout, colours, fonts or copy as seen — take the mechanism, restyle it.
- Do not use lorem ipsum or placeholder copy in a delivered design; write real, short copy or say what copy is still needed.
- Do not add a section, colour, font or animation because it looks impressive — every element must serve the one action.
- Do not ship a design you have not looked at in the prototype at mobile width.
- Do not build components with hard-coded values — every visual property binds to a variable, or the theme will break.
- Do not publish a half-built library — publish once, with version notes, so consuming files are never left on a broken version.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
- `references/figma-workflow.md` — Figma variables, components and properties, auto layout (Hug/Fill/Fixed), prototyping, Dev Mode handoff, libraries and publishing, and what figma.com itself teaches about product design.
