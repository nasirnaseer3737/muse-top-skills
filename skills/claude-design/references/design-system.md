# Design tokens — the numbers behind the skill

Use these exact values as the starting point for any design built with the
`antigravity-design` skill. Change them only as a set, never one at a time.

## Spacing (8px base unit)

| Token | Value | Use |
| --- | --- | --- |
| space-1 | 8px | tight gaps, icon padding |
| space-2 | 16px | card padding, list gaps |
| space-3 | 24px | section inner gaps, side padding |
| space-4 | 32px | component separation |
| space-6 | 48px | mobile section padding |
| space-8 | 64px | desktop subsection padding |
| space-10 | 80px | desktop section padding |
| space-12 | 96px | hero top/bottom padding |
| space-15 | 120px | large section padding |

Rule: every margin, padding and gap is one of these. No 13px, no 27px.

## Type scale (ratio 1.333)

| Role | Size (desktop) | Size (mobile) | Weight | Line-height |
| --- | --- | --- | --- | --- |
| display | 96–160px | 48–64px | 800 | 0.95 |
| h1 | 64–80px | 40–48px | 700 | 1.0 |
| h2 | 40–48px | 32px | 600 | 1.1 |
| h3 | 24–32px | 20–24px | 600 | 1.25 |
| body | 16–18px | 16px | 400 | 1.6 |
| small | 14px | 14px | 400 | 1.5 |
| label | 11–13px | 11–12px | 500–600 | 1.4 |

Body line length: 65–75 characters. Headings use `text-wrap: balance`.

## Colour

- Dominant (60%): off-white `#FAFAF8` or near-black `#111110` — never pure #000/#fff for long text.
- Secondary (30%): a quiet neutral one step from the dominant (`#EDEDE8` on light, `#1E1E1C` on dark).
- Accent (10%): exactly ONE. Pick from the register, e.g. `#E63B12` (bold red), `#0A66FF` (confident blue), `#B5E048` (acid green on off-white). The accent is for the primary CTA and active states only.
- Text: `#171717` on light backgrounds, `#F4F4F0` on dark.
- Muted text: `#6B6B66` on light (check contrast — must still clear 4.5:1 on its background).

## Radius and shadow

- Radius: 8px default; 0px for brutalist register; 16px for soft/organic register. One radius per design.
- Shadow: pick ONE system — either soft shadow (`0 8px 30px rgba(0,0,0,0.08)`) or a 1px border (`1px solid #E5E5E0`). Never both on the same component.

## Breakpoints

- Mobile: 390px (verify first)
- Tablet: 768px
- Desktop: 1280px (content max-width 1200–1280px)
- Wide: 1440px+ (content stays capped, background may bleed)
