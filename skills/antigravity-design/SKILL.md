---
name: antigravity-design
description: Designs modern, high-converting websites and landing pages the way Awwwards winners do — layout, typography, colour, spacing, motion and responsive checks, built from studying every template category on awwwards.com, with an AntiGravity workflow (artifacts, browser preview, visual verification). Use when the user asks to design, redesign or improve a website, landing page or UI, or asks for a design system, a hero section, or a visual review of a page.
license: MIT
compatibility: Agent Skills standard — works in Google AntiGravity (.agents/skills), Claude Code (.claude/skills), Cursor (.cursor/skills or .agents/skills), Codex and other agents that read SKILL.md.
metadata:
  author: nasirnaseer3737
  version: 2.0.0
  studied: Awwwards templates — all 24 categories on awwwards.com/websites/templates/ and market/category/digital-product (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard, Editorial, Business, Food, Fashion, Music, Sports, Events, Education, Technology, Health, Multipurpose) + 2026 SOTD winners (Lando Norris, Scout Motors, Neutomni, LPAS, Colonia Zacamil, Floema, Spyker, Studio Namma, Noomo), Stripe, Linear, Vercel, Apple
---

# AntiGravity Design

Design a website the way the best sites on the internet do it. The goal is not decoration — it is a page that reads clearly, feels intentional, and converts the visitor into the one action that matters.

## When to use

- The user asks for a website, landing page, or page redesign.
- The user asks for a design system, tokens, or a component (hero, pricing, nav, footer).
- The user asks to review or improve an existing page's look.

## When NOT to use

- The user only wants code fixed, data fetched, or copy written with no visual change.
- The user names a different style explicitly (then follow their style, keep this skill's checks).

## Workflow

Follow the steps in order. Do not skip verification (step 8).

### 1. Brief first — 4 questions, answered from the request

Before drawing anything, pin down:

1. **One action** — what should the visitor do? (buy, book, call, sign up). One page, one primary action.
2. **One audience** — who is it for, in one line?
3. **One promise** — the headline's job in 8 words or fewer.
4. **Register** — pick ONE aesthetic lane and commit to it: Editorial, Minimal, Brutalist, Cinematic, Organic, Futuristic, Maximalist. Mixing lanes is how pages turn into trend soup.

If the user did not answer these, infer the most sensible values from the business and state them in one line so they can correct you. Do not ask four separate questions.

### 2. Pick a template category — from Awwwards, not from memory

Open `references/awwwards-templates.md` and pick the category that matches the client's business (Agency, Portfolio, E-commerce, SaaS/AI, Architecture/Real Estate, Local Service, Film/Photo, Resume, Dashboard). Take at most 2 mechanisms from that category + 1 from a 2026 SOTD winner in section 10 of that file. Then, if useful, study 2–3 of the best sites in the same niche (award winners first, then the niche's best commercial sites) and note, for each: what the hero does in the first screen, how the type behaves, where the colour comes from, and what the one action is. Steal the *mechanism*, never the look: a hover that floods a button with colour is a mechanism; the exact colour and font are the other site's identity.

### 3. Structure — the section order that converts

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

Every section earns its place by moving the visitor one step toward the action. A section that does not do that gets cut.

### 4. Layout — grid before decoration

- **Grid:** 12-column desktop grid, content max-width 1200–1280px, side padding 24px (16px on mobile). Break the grid only after mastering it — one deliberate break per page, not five.
- **Spacing:** one base unit, 4px or 8px, and never deviate. Section padding 80–120px desktop, 48–64px mobile. Related items sit close; unrelated sections breathe.
- **Hierarchy:** one dominant element per screen. The eye must land on the headline first, the CTA second, everything else after.
- **Hero:** full-viewport height uses `h-dvh`, not `h-screen`. Headline first, imagery supports it — imagery never replaces the message.
- **Scannable:** short paragraphs (2–3 lines), real subheads, bullets for lists. Nobody reads a wall of text; everybody scans it.

### 5. Typography — type does the work

Typography is the single biggest differentiator between a good page and a great one.

- **Families:** at most two — one display face for headings, one for body/UI. One neo-grotesk (Inter, Neue Montreal, Suisse, Sora, Manrope) can carry almost everything; add ONE contrasting voice only if the register earns it: a high-contrast serif for editorial, or a mono for data/labels.
- **Scale:** pick a ratio and keep it — 1.25, 1.333, 1.5 or 1.618. Example scale (8px base): display 96–160px hero, H1 64–80px, H2 40–48px, H3 24–32px, body 16–18px, small/labels 12–14px.
- **Display type:** large and confident — hero headlines 64px and up on desktop, tracking −0.02em to −0.05em, line-height 0.85–1.05, `text-wrap: balance` on headings, `text-wrap: pretty` on body.
- **Body text:** line-height 1.5–1.7, max 65–75 characters per line. Never set body text below 16px.
- **Labels:** small caps or mono at 11–13px for eyebrows, nav, captions — the "small and confident" UI text that award sites use in the corners.
- **Never:** more than two families, all-caps body text, letter-spacing tweaks without a deliberate reason, or a system font for display headings.

### 6. Colour — commit, don't decorate

- **Rule:** 60% dominant (usually a neutral — white, off-white, near-black), 30% secondary, 10% one accent. One accent colour, used for the CTA and nothing else that competes with it.
- **Source of colour:** monochrome plus imagery is a complete palette. Or commit to ONE bold field colour (a deep red, an acid green) and let everything else stay quiet. Half-committed colour — pale gradients everywhere — reads as generic AI output.
- **Contrast:** body text 4.5:1 minimum (WCAG AA), large text 3:1. Verify with `scripts/check-contrast.py` before calling the design done.
- **Never:** flat rainbow linear gradients, pure #000 on pure #fff for long body text (use #111 on #fafafa or similar), or more than one accent colour fighting the CTA.
- **Dark mode:** if offered, it is a full second palette, not an inverted filter — re-check every contrast pair.

### 7. Components — the parts that repeat

- **Buttons:** one primary style (solid accent, white text, 12–16px padding, 8px radius unless the register says sharp), one ghost/secondary. The primary button appears once per section at most.
- **Cards:** quiet borders or soft shadow — pick one, never both. Same radius, same padding, same image ratio across all cards.
- **Images:** real photography or real product shots beat stock. Every image gets an `alt` text that says what is in it. One image ratio per section.
- **Social proof:** a face, a name, a company, one sentence. Anonymous quotes with no source are decoration, not proof.
- **Forms:** ask for the fewest fields that complete the job. Every extra field costs conversions.

### 8. Motion — identity, not fireworks

- **Purpose:** motion guides the eye and confirms an action. A named easing and one recurring transition motif, used everywhere, is a brand signature.
- **Entrances:** choreographed but fast — content should be readable within ~600ms. A short loader on first visit is fine; a long one is not.
- **Scroll:** scroll-triggered reveals are the standard long-form pattern; keep them subtle (fade + 16–24px rise, once, no re-triggering).
- **Hover:** something should respond — a fill floods, an arrow travels, an image scales 1.03×. Keep the native cursor; a follower may add, never replace.
- **Never:** motion that blocks reading, auto-playing video with sound, parallax that fights scrolling, or animation on every element at once. Respect `prefers-reduced-motion` — with it on, everything appears static.

### 9. Responsive + accessibility — the checks that decide quality

- **Mobile first in verification:** 390px width first, then 768px, then 1440px. No horizontal scroll at any width. Tap targets at least 44×44px. Hero headline must fit without clipping.
- **Accessibility:** semantic headings in order (one H1), focus states visible, alt text on images, colour never the only signal, keyboard can reach every action.
- **Performance:** the design must survive slow networks — system-fallback fonts while webfonts load, images sized to their display size, no layout shift when fonts/images arrive.

### 10. Verify visually — never call it done from code alone

1. Open the page in the browser at 390px, 768px and 1440px. Look at it.
2. Read the hero out loud. If the promise is unclear in one breath, rewrite it.
3. Run `python3 scripts/check-contrast.py <fg> <bg>` for every text/background pair.
4. Check the AntiGravity tells: flat rainbow gradient? Three fonts? Five CTAs? A stock-photo hero with no message? Fix any that appear — these are the marks of generic AI output.
5. Confirm the one action is visible without scrolling on desktop and reachable within two taps on mobile.

## AntiGravity notes

- **Artifacts:** show the design in an artifact (live preview) so the user sees the page, not a description of it. One artifact per design, updated in place.
- **Browser:** use the browser to open the built page and look at the rendered result at mobile and desktop widths before reporting done.
- **Autonomy:** this skill is picked up by description match — keep the description accurate so it fires on design requests and stays quiet otherwise.
- **Install:** workspace scope `<workspace>/.agents/skills/antigravity-design/`; global scope `~/.gemini/antigravity/skills/antigravity-design/` (or `~/.gemini/config/skills/`).

## Do not

- Do not copy another site's layout, colours, fonts or copy as seen — take the mechanism, restyle it.
- Do not use lorem ipsum or placeholder copy in a delivered design; write real, short copy or say what copy is still needed.
- Do not add a section, colour, font or animation because it looks impressive — every element must serve the one action.
- Do not ship a design you have not looked at in the browser at mobile width.

## References

- `references/awwwards-templates.md` — every Awwwards template category studied, with examples and the mechanisms to borrow.
- `references/design-system.md` — tokens: spacing, type scale, colour, radius, shadows.
- `references/patterns.md` — section patterns: hero, proof, pricing, testimonial, FAQ, footer.
