# Framer Workflow

How to work in Framer so the site stays buildable and publishable:
canvas and agent workflow, stacks and grids, components and variants,
breakpoints, effects, CMS, publishing and staging. Grounded in
framer.com as read live on 2026-12-06, Framer 3.0 announcements
(June 2026), and the Framer Academy vocabulary guide (stacks,
variants, overrides, breakpoints, CMS), verified 2026-12-06.

## What framer.com itself teaches

Framer's homepage (read live 2026-12-06) is a product-design lesson
in itself:

- **One clear promise, repeated:** "The website builder for shipping
  standout sites". The headline states the whole product in one line;
  everything below it proves that line.
- **One idea per section:** "Start with the agent", "Refine on the
  canvas", "Publish complete sites instantly" — short headlines, one
  supporting line each, no section trying to say two things.
- **Named social proof, not anonymous quotes:** the page shows a real
  studio project (Haus studio) being built by the agent in the canvas
  itself, plus named templates with named creators (Cohesion by
  Cristian Mielu, Dream Motion by Dev Patel, FintechX by Salim from
  Webestica) and their prices. A real example, a name, a price — one
  sentence of proof each.
- **One accent, one action:** a single "Start" / "Publish" action
  carries the page. The rest of the page is quiet so the action is
  loud.
- **Show the tool doing the work:** the hero is the canvas itself,
  with the agent adding a hero section to a studio site. Framer does
  not describe the product with stock photos — it shows the product
  working.

Borrow the mechanism (one promise, one idea per section, named proof,
show the work), never the look.

## Framer 3.0 — agents, branching, MCP

Framer 3.0 (announced 16 June 2026) changed the workflow from
design-then-publish to design-with-an-agent:

- **Canvas-native Agents:** the design agent works directly on the
  site — it creates pages and sections, makes layouts responsive,
  creates components, adds effects, works with CMS content, analyses
  copy and visual consistency, and organises styles. It is not a
  separate prompt-to-page generator; it edits the same canvas you do.
- **CMS agent:** sets up, organises and updates the entire CMS,
  connecting it directly to the canvas so content and design stay in
  sync.
- **Code agent:** turns ideas into code on the site — from simple
  custom effects to complex interactions.
- **Branching:** an isolated version of a project where you can
  experiment without touching the live site. A branch can hold a
  redesign, an agent-generated variation or a larger structural
  change, then the approved work merges back.
- **External agents / MCP:** work can be triggered from outside the
  editor — update copy from Slack, trigger CMS changes from the
  terminal, ship from a GitHub PR, or drive the site from Claude
  Code, Cursor or Codex. Connect at `https://mcp.framer.com/mcp`
  and review every change on the canvas before publishing.
- **Agent Templates:** templates with built-in design systems and
  skills, made so agents can edit them easily — ask for changes, then
  launch.

The 3.0 workflow, in order: define the site system (goals, audience,
conversion events, sitemap, content model, brand styles) → one bounded
agent pass (one page or section, clear constraints) → refine on the
canvas by hand → branch important changes → run production QA (mobile
and desktop layouts, keyboard access, contrast, motion, forms, links,
metadata, redirects, performance, analytics) → publish and monitor.

## Layout — frames, stacks, grids

Framer borrows Figma's design-tool habits and publishes real websites,
so its layout terms sit between the two worlds.

### Frame

A container whose children use absolute positioning by default. Use
frames for overlaps and precise placement — a badge over an image, a
headline overlapping a shape. A frame is not a layout: children placed
inside it stay exactly where you put them.

### Stack

A Frame with Stack layout applied. Children use relative positioning
in a shared row or column, and the Stack controls gap, padding,
alignment and distribution. It is the nearest thing to Figma auto
layout or a Webflow flex container. Use Stacks for content that should
flow — nav links, card rows, form fields, a hero's headline + line +
button. A stack that wraps its children in one direction and stays
tidy when copy changes length is doing its job; a stack you keep
nudging with pixel offsets is a frame in disguise.

### Grid

A layout for rows and columns that share tracks; gaps and minimum
column widths are set on the parent. Use grids for repeated content —
service cards, a portfolio index, a pricing row — where every cell
should hold the same track. Column and row spans work on grid
children.

| Framer term | What it does | Nearest Figma concept |
| --- | --- | --- |
| Frame | Absolute positioning, overlaps, precise placement | Plain frame without auto layout |
| Stack | Row or column, gap/padding/alignment/distribution | Auto layout, vertical or horizontal |
| Grid | Shared row/column tracks, min column widths | Auto layout grid flow |

## Breakpoints — minimum-width logic

A Framer breakpoint is an alternate layout for a viewport range, and
the width shown is the **minimum** viewport width where it becomes
active. This runs the opposite way from Webflow, where a smaller
breakpoint applies at and below a width. Do not copy Webflow breakpoint
numbers blindly.

- **Primary breakpoint:** the layout new breakpoints inherit from.
  Design it first (desktop, 1200px in Framer's own canvas); each
  breakpoint overrides only what it needs.
- **Inheritance:** a change on the primary breakpoint flows down to
  every smaller breakpoint unless that breakpoint overrides it. A
  value changed on a small breakpoint stays local to that breakpoint.
- **Check three widths:** 390px, 768px, 1440px. No horizontal scroll
  at any width; the hero headline must fit without clipping; tap
  targets at least 44×44px.
- **What to change per breakpoint:** stack direction (row → column),
  font sizes, padding, which elements hide. What not to change:
  the section order or the one action.

## Components, variants and overrides

A component is a reusable unit that can hold alternate layouts,
styles and interactive states. Build one, use it everywhere; editing
the component updates every instance.

- **Variant:** an alternate appearance of the same component. A button
  with Primary, Secondary and Outline variants. A card with Default
  and Featured. A nav with Desktop and Mobile arrangements.
- **Primary variant:** the variant whose structure and values the
  others inherit. Keep it the most-used state, not the fanciest.
- **Overrides (variant overrides):** the differences a non-primary
  variant stores from the primary variant, highlighted in purple and
  resettable. If a variant looks wrong, check its purple overrides
  first — a stray override is the usual cause.
- **Hover and press states:** states branched from a variant that
  Framer animates in Preview. Every primary CTA gets a hover state;
  every button gets a press state.
- **Component variables:** values passed into instances so text and
  images move between variants — the nearest thing to component
  props. A card swaps in any button without knowing which one.
- **Instance:** a placed copy with its own variant control and its
  own text or image values. Changing an instance's text never touches
  the component; changing the component's structure touches every
  instance.

### Code overrides and code components — the escape hatch

Framer uses "override" in two unrelated ways. Do not confuse them.

- **Code override:** a small React and TypeScript function attached
  to a layer to change its behaviour. It is **not active on the
  canvas** — only in preview and on the published site — and it must
  pass through existing props and refs or it can break Framer's
  built-in behaviour. Use variants and effects first; a code override
  is the last resort, and it must be tested in preview, never trusted
  from the canvas.
- **Code component:** a React 18 component written in Framer's code
  editor that renders on canvas, in preview and on the live site.
  Use it for things the visual tools cannot build at all (a custom
  chart, a live calculator), not for a layout the canvas already does.

## Effects and motion

- **Appear effect:** animates a layer from a starting state to its
  design when it first becomes visible. Presets: Fade, Scale, Flip,
  Slide In.
- **Appear triggers:** On Appear, On Scroll (by scroll direction),
  Layer in View, Section in View.
- **Transition:** the timing for an effect. **Spring is the default**,
  with easing curves available. Keep springs gentle — the motion
  should settle, not bounce.
- **Rules:** one motion idea per section. Hero: one entrance (fade +
  slight rise, 0.6–0.8s). Scroll: stagger cards by 60–90ms, never all
  at once. The CTA never animates in late. A visitor who disables
  motion must still get the whole page.

## CMS — collections, fields, items, pages

The CMS is where Framer earns its place over a static design tool:
structured content drives real pages, and the design stays attached
to the content.

- **Collection:** a group of related content — articles, team
  members, services, case studies.
- **Field:** defines the text, images, dates, links and other values
  every item holds. Define fields before adding items, or the first
  ten items will each have a different shape.
- **Item:** one record in a collection. Each item gets a **slug** —
  its URL segment.
- **Collection list:** shows several items in an index, grid or
  featured section. Bind it to the same card component the static
  sections use.
- **Detail page:** one reusable layout that shows each item in full.
  Design it once; every item inherits it.

### Plan reality — count collections early

Framer's pricing page (checked 30 October 2026) listed Basic at $10
a month and Pro at $30 a month on yearly billing, Free at $0. The
limits that decide a design:

| Feature | Free | Basic | Pro |
| --- | --- | --- | --- |
| Custom domain | No | Yes | Yes |
| Pages | 1,000 per pricing FAQ | 30 | 150 |
| CMS collections | 10 per pricing FAQ | 2 | 10 |
| CMS items | Not listed | 1,000 | 2,500 |
| Staging environment | Not listed | Not listed | Listed |
| Site redirects | Not listed | Not listed | Listed |

Basic allows 2 collections, so posts plus categories already uses the
whole allowance — plan the content model before promising a blog with
categories, tags and authors. Prices and limits change; check
framer.com before budgeting.

## Publishing — the site ships with the design

"Publish complete sites instantly — Hosting, CMS, analytics, SEO, and
AEO are already there, so you can go live without a separate build
process." That is the whole point of Framer: there is no build step,
no separate host, no handoff.

- **Publish** puts the current canvas live. Every publish creates a
  **version** — the site keeps its history.
- **Staging and versions (Pro):** with staging on, the custom domain
  can stay on a chosen version while the base domain shows the
  latest. Use it for redesigns and CMS migrations.
- **SEO + AEO:** every page needs a real title, meta description,
  Open Graph image and a readable slug. Framer ships the fields; fill
  them in instead of leaving the defaults.
- **Redirects (Pro):** when a slug changes, add a redirect — a
  renamed page without one is a broken link in every search result.
- **Analytics:** built in — watch conversions and errors after
  publish and iterate from real behaviour, not from appearance alone.

### From Figma or Webflow

- **From Figma:** copy layers with the Figma to HTML with Framer
  plugin, then check fonts, images, spacing and responsive behaviour
  — Framer's own lesson advises exactly that check.
- **From Webflow:** rebuild classes as Framer text and colour styles,
  components or variables, and import CMS content by CSV one
  collection at a time. Rebuild breakpoints with Framer's
  minimum-width logic in mind.

## Sources

- framer.com homepage, read live 2026-12-06 — "The website builder
  for shipping standout sites", design agent, refine on the canvas,
  publish instantly (hosting, CMS, analytics, SEO, AEO), MCP at
  mcp.framer.com/mcp, Agent Templates, template marketplace.
- Framer 3.0, announced 16 June 2026 — canvas-native Agents, CMS
  agent, code agent, Branching, External Agents, redesigned
  Community.
- Framer Academy / Help / Developers docs via the Framer vocabulary
  guide (updated 6 Nov 2026, sources read 30 Oct 2026) — Frames vs
  Stacks, Stacks vs grids, Breakpoints, Component variants, Overrides
  introduction, Code components introduction, Appear effect, Getting
  started with the Framer CMS, Staging and versions, Importing from
  Figma and the web, Webflow to Framer guide, Framer pricing.
