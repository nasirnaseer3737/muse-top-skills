# Figma Workflow

How to work in Figma so the file stays buildable: variables, components,
auto layout, prototyping, Dev Mode handoff, libraries. Grounded in Figma's
own Help Center (auto layout guide, verified 2026-12-05), 2026 design-system
best practice guides, and figma.com as read live on 2026-12-05.

## What figma.com itself teaches

Figma's homepage (read live 2026-12-05) is a product-design lesson in
itself:

- **One clear promise, repeated:** "The collaborative canvas for design,
  code, and AI" / "Build with the full-stack creative canvas". The
  headline states the whole product in one line; everything below it
  proves that line.
- **One idea per section:** "Move fast in the right direction on an
  AI-native canvas", "One workspace for your entire product development
  process", "Powerfully expressive. Incredibly precise." — short
  headlines, one supporting line each, no section trying to say two
  things.
- **Named social proof, not anonymous quotes:** "Everyone is able to
  influence, inspire, and give input without ever leaving the design
  file" — Francisco Seiz, Senior Design Director, Code and Theory —
  plus the number "95% of the Fortune 500 uses Figma". A face, a name,
  a company, one sentence, one number.
- **One accent, one action:** a single "Get started" CTA carries the
  page. The rest of the page is quiet so the action is loud.

Borrow the mechanism (one promise, one idea per section, named proof,
one CTA), never the look.

## Variables — design tokens

Variables are Figma's way of storing reusable values: colour, number,
string and boolean. They are the backbone of every serious system in
2026 — variables graduated from beta into the foundation, and modes now
routinely cover brand, density, locale and platform on the same
component tree.

### Collections: primitives first, semantics second

Create at least two collections:

- **Primitives** — the raw palette and scales: `blue/600`, `grey/100`,
  `space/16`, `radius/8`. Hide these from publishing, or scope them so
  designers do not apply them directly.
- **Semantics** — role-based aliases pointing at primitives:
  `color/text/primary`, `color/surface/subtle`, `space/inset/m`.
  Components use only semantic variables.

A healthy token graph has three layers: primitives (raw values),
semantic tokens (intent — `surface-default`, `text-primary`,
`border-subtle`, `action-primary-bg`, `focus-ring`), and component
tokens (`button-primary-bg`, `card-padding-x`, `input-border-hover`).
Designers and engineers reach for semantic tokens almost exclusively.

### Modes — one component, every theme

A mode is an alternative set of values for the same variables. Light
and Dark are the minimum; add Brand, Density or Locale modes only when
a real need exists. Components switch mode automatically according to
the frame they sit in, so one button component renders correctly in
every theme with no extra variants. Switching a top-level frame from
Light to Dark is one click — the entire UI updates without touching a
single layer — but only if every value is bound to a variable. A
hard-coded hex anywhere breaks the switch.

### Scoping and code syntax

- **Scope** each variable so it appears only where it belongs: a text
  colour variable only in the text colour picker, a spacing variable
  only in gap and padding fields. Unscoped variables invite misuse.
- **Code syntax:** add the CSS custom property name to every variable
  (for example `--color-text-primary`), so Dev Mode shows developers
  the exact token they should use.
- **Naming:** one convention across design and code, agreed upfront —
  `category/role/variant` in Figma (`color/background/subtle`,
  `spacing/gap/md`, `radius/md`) maps one-to-one to CSS custom
  properties. Component names are purpose-based too: `button/primary`,
  `input/default` — never `button/blue` or `bigcard`.

### Variables vs styles

Variables suit single values that change by context; styles suit
composite properties (gradients, multi-layer fills, full text
compositions). Most systems end up with both. A style cannot be used
inside another style or a variable; variables can be applied to styles
and to other variables. Rule of thumb: brand colours, spacing and
corner radius are variables; gradients and multi-layer fills are
styles.

## Components and properties

A component without variants is a sketch. A component with thirty
variants is a maintenance bomb. The sweet spot is a small set of
orthogonal properties — type, size, state, icon — that compose into
the variants you actually need:

- **Boolean properties** for icons and loading states.
- **Instance swap properties** for slot-style content (a card swaps in
  any button without knowing which one).
- **Variant properties** only for the axes that genuinely change layout
  or colour.
- **Nested instances:** a card uses a button component; never redraw a
  button inside a card.
- **Hidden auto layout frames** let a single component flex from
  compact to comfortable without a separate variant.

Test of a good component: change its label to the longest realistic
copy and switch its frame from Light to Dark. If it holds its shape
and re-themes with no edits, it is done. If it breaks, the fault is
almost always a missing auto layout frame or a hard-coded value.

### Library structure — three levels, no more

1. **Foundations library:** variables (colour, spacing, radius,
   typography values), text and effect styles, icons.
2. **Components library:** core components built only with foundation
   variables.
3. **Product files:** screens and product-specific components,
   consuming the libraries.

Publish from a small number of library files with clear versioning.
Publishing a library takes a paid plan and a Full seat (per Figma's
Help Center as of October 2026); creating variables, styles and
components works on any plan, so build the whole system before the
paywall shows up. Change a value once in the library, publish it, and
consuming files get the update instead of holding stale copies. Use
Dev Mode's Compare changes after a library update so developers see
exactly what moved.

## Auto layout — the layout system

Auto layout arranges the children of a frame by rules instead of fixed
x and y positions, so designs respond dynamically when content
changes — the way a real web page behaves. It is available on every
Figma plan and needs edit access to the file. Since the July 2026
update, new frames use the updated, CSS-like version, and Dev Mode
code maps even closer to flexbox.

### Adding it

Select one or more layers and press **Shift+A** (or right-click →
Add auto layout). Figma wraps them in a frame. Then pick a flow —
vertical, horizontal or grid (with optional wrap) — set the gap
(distance between items) and the padding (space between the frame edge
and its contents), choose alignment, and set each layer's resizing.
Auto layout only exists on frames, so a hero or a row of cards is a
frame; sections on the canvas have none and are only labels for
finding screens.

### Hug vs Fill vs Fixed — the one question

Ask what should decide the size of the layer. If it is the words or
icons inside it, the box follows its content: **Hug**. If it is the
space it sits in, the box follows its parent: **Fill**. If it is
neither — the thing is the same size on every screen — the box follows
nothing: **Fixed**. Set each one separately for width and height, from
the W and H menus in the right panel.

| Setting | Works on | What it does | Typical use |
| --- | --- | --- | --- |
| Hug contents | Auto layout frames | Resizes to fit children plus padding | Buttons, tags, text groups |
| Fill container | Children of auto layout frames | Stretches to fill the parent's free space | Inputs, card bodies, columns |
| Fixed | Any frame or layer | Keeps an exact width/height | Icons, avatars, device frames |
| Min / max | Any frame or layer | Limits how small or large a layer gets | Responsive cards, text at readable width |

Three rules explain most surprises:

- Typing a number into width or height, or dragging a layer's edge,
  switches that axis to **Fixed**.
- If any child is set to **Fill container**, a parent set to Hug on
  that axis stops hugging and becomes **Fixed**.
- Fill is only available to children of an auto layout frame, never
  on a top-level frame. A Fill button on a 1200px-wide desktop form is
  a 1200px-wide button — add a max width.

CSS equivalents, for handoff: Hug ≈ `fit-content`, Fill ≈ `flex: 1`
on the main axis / `align-self: stretch` on the cross axis, Fixed ≈
a set px width/height. Grid flow: Fill tracks share space in
fractional units (`fr`); column/row span works on Fill children.

### Shortcuts

- **Shift+A** — add auto layout to the selection.
- **Option+Shift+A** (Mac) / **Alt+Shift+A** (Windows) — remove it.
- **Double-click an edge** of an auto layout frame — set that axis to
  Hug contents.
- **Option/Alt + double-click an edge** — set that axis to Fill
  container.

## Prototyping

- **One flow per prototype:** the visitor's path to the one action.
  Prototype the happy path first.
- **Interactions:** On click / On hover for buttons and links;
  **Smart Animate** for movement between frames — it animates matching
  layers, so keep layer names identical across frames or the animation
  breaks.
- **Variables in prototypes:** use boolean and string variables for
  real states (menu open/closed, a field filled, a toggle on) instead
  of duplicating whole screens per state.
- **Honesty check:** a button that does nothing when clicked either
  gets wired or gets removed before review.

## Dev Mode handoff

Dev Mode is where the system pays for itself: inspect values, code
connect, annotations, and diff turn handoff from a guessing game into
a contract.

- **Inspect:** read the file the way a developer will — every value
  shown should be a variable with code syntax, not a hard-coded hex.
- **Code Connect:** link Figma components to their code counterparts
  so developers see the real component name, not a layer name.
- **Annotations:** mark the places where a value is a judgment call
  (a custom radius, a one-off gap) so nobody has to guess.
- **Compare changes:** after a library publish, show exactly what
  moved before developers rebuild.
- **Tokens Studio / Style Dictionary:** when the pipeline exists, the
  same variables export as CSS, iOS and Android values that stay in
  sync with the file.

## Figma AI — what it is good for

Figma's built-in agent (live on figma.com, 2026-12-05) works in the
same space with shared context: ask it to add motion to designs,
document a design system, and implement feedback. Use it for
mechanical work across instances and keep judgment work — register,
hierarchy, copy — human. Never let generated content ship
unverified: it invents copy and picks generic layouts.

## File organisation

One file per product area, pages in this order:

1. **Cover** — file name, purpose, status, owner.
2. **Foundations** — variables, text styles, effect styles.
3. **Components** — the library: every component, every state.
4. **Screens** — desktop frames (1440px) and mobile frames (390px),
   side by side.
5. **Prototype** — the flows, wired and playable.

A file that mixes library components and product screens on one page
is a file nobody can maintain. Name everything the way the code does,
and the handoff reads itself.

## Sources

- Figma Help Center, "Guide to auto layout in Figma" —
  help.figma.com/hc/en-us/articles/360040451373 — Shift+A, Hug /
  Fill / Fixed / min-max, grid flow, CSS mapping (verified
  2026-12-05).
- Figma design-system best practices, 2026 — variables as tokens
  (primitive + semantic collections, modes, scoping, code syntax),
  components with properties, three-level library structure,
  publishing needs a paid plan + Full seat.
- figma.com homepage, read live 2026-12-05 — "The collaborative
  canvas for design, code, and AI", 95% of the Fortune 500, one
  workspace, AI-native canvas, named social proof.
