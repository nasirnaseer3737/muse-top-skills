# Webflow Workflow

How to work in Webflow so the site stays buildable and publishable:
Designer and AI workflow, classes and combo classes, flexbox and grid,
the desktop-first breakpoint cascade, components with properties and
slots, GSAP-powered interactions, CMS collections, page branching,
publishing and staging. Grounded in webflow.com as read live on
2026-12-07, 2026 Webflow reviews, and the Webflow breakpoint model
(desktop-first, max-width down, min-width up), verified 2026-12-07.

## What webflow.com itself teaches

Webflow's homepage (read live 2026-12-07) is a product-design lesson
in itself:

- **One clear promise, repeated:** "Build for what's next" — "Webflow
  gives every team the tools to build, manage, and grow a website
  that drives real revenue." The headline states the whole product in
  one line; everything below it proves that line.
- **One idea per section:** "Build and launch websites without filing
  a ticket", "Publish content without a developer", "Optimize for
  conversion", "Collaborate in a shared workspace", "Drive traffic
  from search and from AI" — short headlines, one supporting line
  each, no section trying to say two things.
- **Named social proof, not anonymous quotes:** the page shows real
  numbers attached to real companies — Copy.ai with $4M+ in pipeline
  attributed to organic content and 100 landing pages built in 2
  hours, ABM with $200M in new pipeline post-launch, Arkose Labs
  with a Lighthouse score up from 27 to 81, Brand Innovation Lab
  with a 49.5% reduction in development time. A real company, a real
  number, one sentence of proof each.
- **One accent, one action:** a single "Start building" action
  carries the page. The rest of the page is quiet so the action is
  loud.
- **Show the tool doing the work:** the hero is the product itself —
  the Designer, the canvas, real sites built in Webflow (Dyson, Paul
  Kalkbrenner, Wispr Flow). Webflow does not describe the product
  with stock photos — it shows the product working.

Borrow the mechanism (one promise, one idea per section, named proof
with numbers, show the work), never the look.

## Webflow in 2026 — the agentic web platform

Webflow's homepage now calls itself "the agentic web platform for
modern businesses", and the 2026 product work backs that up:

- **Webflow AI:** an AI site builder that generates a full site from
  a brief, designs new sections from the site's existing design
  system, generates React code components, and creates CMS items in
  bulk. The AI Assistant writes alt text, meta titles, meta
  descriptions and schema markup from the site's existing content.
  AI credits are tied to the Workspace plan — check the current
  allowance before promising a volume of AI work.
- **MCP server:** connect Claude, Cursor or Microsoft Copilot to
  Webflow through its MCP server — build on-brand content, work with
  site data and manage the site from the tools already in use. Review
  every change in the Designer before publishing; the agent edits,
  the human approves.
- **Webflow Cloud:** host and run full-stack web apps alongside the
  site — SQLite, key-value and object storage included up to set
  limits — without managing separate infrastructure.
- **Webflow Analyze and Optimize:** Analyze adds clickmaps and
  scrollmaps from real traffic; Optimize runs A/B tests and
  personalisation, including multi-variable AI tests, on Webflow
  sites and on sites built elsewhere.
- **Webflow AEO:** tracks how AI systems crawl the site, how visible
  it is in AI answers, and what content gets cited — the 2026 answer
  to "optimise for search" now includes "optimise for AI answers".
- **Page branching:** branch any page (static or CMS), make changes
  in a safe space, resolve conflicts with the main site, and merge
  when ready. Track branch activity in the Site Activity log.
- **Shared Libraries:** share components, variables and assets across
  multiple sites, with change management — designers review and
  accept updates to a shared library from one dashboard.
- **Client payments:** Workspace owners can hand site billing to the
  client directly, so the client pays for their own site plan,
  bandwidth and add-ons.

The 2026 workflow, in order: define the site system (goals, audience,
conversion events, sitemap, content model, brand styles) → one bounded
AI or manual pass (one page or section, clear constraints) → refine in
the Designer by hand → branch important changes → run production QA
(mobile and desktop layouts, keyboard access, contrast, motion, forms,
links, metadata, redirects, performance, analytics) → publish to
staging, check it live, then publish to the custom domain and monitor.

## The Designer — a visual CSS editor

Webflow is a visual website builder that gives full control of the box
model, CSS classes, flexbox, grid and responsive breakpoints through a
visual UI — the only no-code builder designers respect, because it
exposes the real primitives instead of pre-made blocks.

- **Elements are real HTML:** every element placed on the canvas is
  a real HTML element — Section, Container, Div Block, Heading,
  Paragraph, Image, Link Block, Form, Collection List. Set the HTML
  tag on each element (use H1 once, real nav/footer/section tags),
  because the tag is the SEO and accessibility structure.
- **The Style panel is the stylesheet:** every choice in the Style
  panel — layout, spacing, typography, backgrounds, borders, effects
  — becomes a selector and declarations in the site's stylesheet.
  There is no separate "design" layer and "code" layer; the design
  is the code.
- **Navigator:** the layer tree on the left is the document order.
  A badly ordered Navigator is bad SEO and bad keyboard navigation,
  exactly like a badly ordered HTML file.
- **Preview and publish:** the Designer previews the site at any
  breakpoint; publishing puts it on the `webflow.io` staging domain
  or the custom domain. Every publish creates a version — the site
  keeps its history, and backups can restore an earlier version.

## Classes and combo classes

Classes are the whole maintainability story in Webflow. A class is a
named set of styles; every element with that class shares them, and
editing the class updates every element at once.

- **One class per job:** `Button Primary`, `Heading 1`, `Card
  Service`, `Section Large`. Purpose-based names, never colour-based
  (`Button/Blue` breaks the day the brand changes colour).
- **Combo classes carry only differences:** add a second class to an
  element — `Button Primary` + `Large` — and the combo class stores
  only what differs from the base class. A combo class that restyles
  everything is a new class in disguise; split it.
- **Global classes for type:** every size in the type scale is a
  class, so a size change is one edit. Set type classes on the
  `All Headings` / `All Paragraphs` tag level first, then override
  with classes where a section needs its own voice.
- **Class hygiene:** duplicate classes, unused classes and one-off
  inline styles are the three ways a Webflow site rots. Clean
  unused classes before publish; never style an element without a
  class unless it is genuinely unique.
- **Variables for values:** hold colours, typography and spacing in
  Webflow variables. Classes use variables, never hard-coded values —
  a brand colour change is then one edit, not a hundred.

## Layout — box model, flexbox, grid

- **Box model:** every element is content → padding → border →
  margin, with `box-sizing: border-box` set globally, so a width of
  300px stays 300px when padding is added. Set widths in relative
  units where they should flex (%, rem, vw) and pixels where they
  must not.
- **Flexbox:** the default layout tool for anything that flows — nav
  links, card rows, form fields, a hero's headline + line + button.
  Set direction, gap, alignment, justification and wrap on the
  parent; never nudge children with pixel offsets.
- **Grid:** the tool for repeated content where cells should hold the
  same track — service cards, a portfolio index, a pricing row.
  Set columns, rows, gaps and minimum column widths on the parent;
  column and row spans work on grid children.
- **Containers:** build each section inside a Section element with a
  Container (max-width 1200–1280px, side padding 24px, 16px on
  mobile) so the layout holds at every breakpoint. Break the grid
  only after mastering it — one deliberate break per page, not five.

| Webflow tool | What it does | Use for |
| --- | --- | --- |
| Div Block / Section | Plain container, block layout | Structure, overlaps with absolute positioning |
| Flexbox | Row or column, gap/alignment/wrap | Anything that flows — nav, card rows, forms |
| Grid | Shared row/column tracks, min widths | Repeated content — cards, galleries, pricing |

## Breakpoints — desktop-first cascade

Webflow is **desktop-first with a bidirectional cascade**. The
Desktop breakpoint is the base: a style set there has no media query
and applies at every width. This is the opposite of Framer, where
breakpoints are minimum-width — do not copy Framer breakpoint numbers
blindly.

| Breakpoint | Width | Media query written | Inherits from | Present by default |
| --- | --- | --- | --- | --- |
| Desktop (base) | 992px and above in practice, no limit | none: the base rule | none | yes |
| Tablet | 991px and below | `@media screen and (max-width: 991px)` | Desktop | yes |
| Mobile landscape | 767px and below | `@media screen and (max-width: 767px)` | Tablet | yes |
| Mobile portrait | 478px and below | `@media screen and (max-width: 478px)` | Mobile landscape | yes |
| 1280 | 1280px and above | `@media screen and (min-width: 1280px)` | Desktop | no, added on demand |
| 1440 | 1440px and above | `@media screen and (min-width: 1440px)` | 1280 when present, else Desktop | no, added on demand |
| 1920 | 1920px and above | `@media screen and (min-width: 1920px)` | 1440 when present, else Desktop | no, added on demand |

Three facts that trip people up:

- **The Desktop breakpoint has no width of its own.** It is the base
  rule, and it cannot be changed or reassigned — it is always the
  default starting point for styling.
- **The widths are fixed.** The thresholds 991, 767 and 478 pixels,
  and 1280, 1440 and 1920 for the larger breakpoints, are set by
  Webflow — you add or remove breakpoints, you do not move them.
- **A style set on a breakpoint overrides the inherited one on that
  breakpoint and on every breakpoint that inherits from it.** A
  change on Desktop flows down to Tablet, Mobile landscape and
  Mobile portrait unless a smaller breakpoint overrides it; a change
  on Tablet flows down to both mobile breakpoints. The Style panel
  shows which values are inherited and which are overrides — check
  the override indicators at every breakpoint, because a property
  that looks right on Desktop can carry a stale override below it.

Practical rules:

- **Design Desktop first.** Set the base styles there, then move
  down the breakpoints and override only what needs to change:
  flex direction (row → column), font sizes, padding, which elements
  hide. Never change the section order or the one action per
  breakpoint.
- **Check three widths:** 390px, 768px, 1440px. No horizontal scroll
  at any width; the hero headline must fit without clipping; tap
  targets at least 44×44px.
- **Isolate with classes when needed:** if one element must look
  radically different between viewports, use a combo class or a
  unique class applied only where needed, or `display: none` on the
  breakpoint where it should not appear — never rebuild the same
  section twice with different classes unless there is no other way.

## Components, properties and slots

A component is a reusable unit that can hold alternate layouts,
styles and interactive states. Build one, use it everywhere; editing
the component updates every instance. (Webflow's older name for the
same idea was Symbols.)

- **Component:** a nav, a button, a card, a footer — built once,
  placed as instances everywhere. Change the component, every
  instance follows.
- **Variants:** alternate appearances of the same component — a
  button with Primary, Secondary and Outline variants; a card with
  Default and Featured; a nav with Desktop and Mobile. Keep the axes
  orthogonal — type, size, state — and keep the primary variant the
  most-used state, not the fanciest.
- **Component properties:** values passed into instances so text,
  images and links move between instances — the nearest thing to
  component props. A card swaps in any button without knowing which
  one.
- **Slots:** named areas inside a component where an instance can
  drop in its own content — a card's media slot can hold an image, a
  video or nothing at all.
- **Instance:** a placed copy with its own property values. Changing
  an instance's text never touches the component; changing the
  component's structure touches every instance.
- **Shared Libraries:** for agencies and teams — components,
  variables and assets shared across multiple sites, with change
  management so designers review and accept library updates from
  one dashboard.

## Interactions and motion — powered by GSAP

Webflow acquired GSAP (GreenSock Animation Platform) in late 2024,
and its capabilities are integrated into the Interactions panel:
build scroll effects, hover states, page transitions and timeline
sequences visually, without code.

- **Triggers:** page load, scroll into view, mouse click, mouse
  hover, mouse move, scroll position, element trigger, page trigger.
  Pick the trigger that matches the moment, not the flashiest one.
- **Animations:** a timeline of actions — move, scale, rotate,
  opacity, filter, size — with easing curves and durations. Stagger
  cards by 60–90ms, never all at once.
- **Tailor to breakpoints:** an interaction can behave differently
  per breakpoint. A hover effect that works on desktop does nothing
  on a phone — give touch users the same information without the
  hover.
- **Reduced motion:** adapt designs for reduced motion so sites are
  accessible — a visitor who disables motion must still get the
  whole page.
- **Rules:** one motion idea per section. Hero: one entrance (fade +
  slight rise, 0.6–0.8s). The CTA never animates in late. Never
  parallax on body text, never an infinite loop on the hero, never an
  animation that delays the one action.

## CMS — collections, fields, items, pages

The CMS is where Webflow earns its place over a static design tool:
structured content drives real pages, and the design stays attached
to the content.

- **Collection:** a group of related content — articles, team
  members, services, case studies, products.
- **Field:** defines the text, images, dates, links, references and
  multi-references every item holds. Define fields before adding
  items, or the first ten items will each have a different shape.
- **Item:** one record in a collection. Each item gets a **slug** —
  its URL segment.
- **Collection List:** shows several items in an index, grid or
  featured section, with filters and sort order. Bind it to the same
  card component the static sections use.
- **Collection Template page:** one reusable layout that shows each
  item in full. Design it once; every item inherits it.
- **Editor mode:** a simplified content interface where non-technical
  team members update text, images and CMS entries directly on the
  published page, without opening the Designer.

### Plan reality — count collections early

Webflow splits billing in two: a **site plan** pays for hosting each
site, a **Workspace plan** pays for collaboration, staging and code
export. The 2026 site plans (checked December 2026):

| Feature | Starter (free) | Basic | Premium |
| --- | --- | --- | --- |
| Price | $0 | $15/month billed yearly ($25 monthly) | $25/month billed yearly ($39 monthly), marked New |
| Custom domain | No (webflow.io) | Yes | Yes |
| Static pages | 2 | 150 | 150 |
| CMS | No | No | Yes — 40 collections, 20,000 CMS items |
| Extras | Webflow AI, MCP server | — | Code components, site search, form file uploads |

Basic has no CMS at all — a blog, a portfolio index or a case-study
section needs Premium. Ecommerce is a separate plan (Standard $29,
Plus $74, Advanced $212 per month billed yearly). Prices and limits
change; check webflow.com before budgeting or promising a structure.

## Publishing — hosting, SEO, AEO and analytics

"Publish complete sites instantly" is the whole point of Webflow:
there is no build step, no separate host, no handoff. Hosting runs
on AWS infrastructure with a global CDN, automatic SSL and a stated
99.99% uptime.

- **Publish** puts the current site live on the custom domain, or on
  the `webflow.io` staging domain first. Every publish creates a
  **version** — the site keeps its history, and backups can restore
  an earlier version.
- **Page branching:** a redesign or a CMS migration goes on a branch
  first, then merges back. The live site never carries an unreviewed
  experiment.
- **SEO:** every page needs a real title, meta description, Open
  Graph image and a readable slug. Add schema markup, a sitemap and
  301 redirects when a slug changes. Webflow ships the fields; fill
  them in instead of leaving the defaults.
- **AEO:** Webflow AEO tracks how AI systems crawl the site, how
  visible it is in AI answers, and what content gets cited — optimise
  content for humans and AI, not just for search rankings.
- **Analytics:** Webflow Analyze adds clickmaps and scrollmaps from
  real traffic, and built-in analytics watch conversions and errors
  after publish — iterate from real behaviour, not from appearance
  alone.
- **Code export:** export the site's HTML, CSS and JavaScript at any
  time (on plans that include it). The Designer, CMS and hosting are
  proprietary and cloud-only — the export is the code, not the
  platform.

### From Figma or Framer

- **From Figma:** rebuild the design as Webflow classes, components
  and variables — a Figma frame becomes a Section or Div Block, auto
  layout becomes flexbox or grid, Figma variables become Webflow
  variables. Check fonts, images, spacing and responsive behaviour
  after the rebuild; a copied layout is not a finished site.
- **From Framer:** rebuild classes as Webflow classes, Framer
  components as Webflow components, and Framer's minimum-width
  breakpoints as Webflow's desktop-first cascade — a value set on
  Desktop flows down in Webflow, the opposite of Framer. Import CMS
  content by CSV one collection at a time.

## Sources

- webflow.com homepage, read live 2026-12-07 — "Build for what's
  next", the agentic web platform, marketing/agency/engineering
  sections, GSAP-powered interactions, page branching, Shared
  Libraries, Webflow AI, MCP server, Webflow Cloud, Analyze and
  Optimize, AEO, client payments, named customer proof (Copy.ai
  $4M+ pipeline, ABM $200M pipeline, Arkose Labs Lighthouse 27→81,
  Brand Innovation Lab 49.5% faster, 300,000+ brands).
- 2026 Webflow reviews (BestStacked, FruitPunch, Techpresso,
  Marketer-UX) — visual CSS editor, box model, classes, flexbox and
  grid, CMS collections, GSAP interactions, AI Site Builder,
  Localization, 2026 site plans (Starter free, Basic $15/month
  yearly, Premium $25/month yearly with 40 collections and 20,000
  CMS items, ecommerce $29/$74/$212), Workspace vs site plan split,
  EU hosting, Webflow MCP in Microsoft Copilot.
- Webflow breakpoint model (Irurueta docs, checked against official
  documentation 2026-10-28; Flowradar; Webflow forum) — desktop-first
  bidirectional cascade, Desktop base with no media query, max-width
  991/767/478 going down, min-width 1280/1440/1920 going up, base
  breakpoint cannot be changed, override indicators in the Style
  panel.
- Webflow Visual Developer Certification study book (exam guide March
  2026, v1.0) — Layout & styling 15%, Interactions & animations 9%,
  Components 8%, Design systems 6%, CMS 18%, SEO/accessibility/
  performance 15%: flexbox, grid, box model, breakpoints, relative
  units, style inheritance, class management, combo classes,
  triggers, component properties, slots, shared libraries, reference
  and multi-reference fields, Collection lists, Collection templates.
