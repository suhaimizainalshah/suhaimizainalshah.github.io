# DESIGN.md — aibenar.dev (home site)

Source of truth for any agent building pages on the home site
(suhaimizainalshah.github.io, served as aibenar.dev). Read this before
writing CSS. Values below are taken from the live `index.html` tokens.

## 1. Visual theme and atmosphere

A public ledger, not a startup landing page. Paper, ink, ruled lines,
one deep green and one restrained gold. Calm, documentary, trustworthy:
the site is evidence for AI governance work, so it should look like a
well-kept record. No purple gradients, no frosted glass, no soft
drop-shadow cards, no stock-photo heroes.

## 2. Colour palette and roles

Light mode tokens (dark mode mirrors them, see `index.html`):

- `--paper:#f7f8f6` page background
- `--surface:#ffffff` raised surfaces
- `--band:#eef1ee` alternating section band
- `--ink:#15231f` primary text
- `--muted:#52615b` secondary text
- `--rule:#dbe2dd` hairline rules and borders
- `--ledger:#1b5e4f` primary brand green: links, key actions, markers
- `--gold:#8a6a1f` and `--gold-bright:#c9a227` accent only: focus
  rings, underlines on the current nav item, one highlighted figure
- `--gold-soft:#f3ead0` pale gold wash for callouts

Gold is a highlighter pen, not a paint colour. If everything is gold,
nothing is (Von Restorff).

## 3. Typography

- Headings and display: self-hosted Fraunces (serif stack fallback:
  Charter, Georgia). Editorial, bookish, never geometric-sans tech.
- Body: system sans (`system-ui` stack), 1.0625rem / 1.65.
- Colophon line, keep verbatim: "Set in Fraunces and system sans.
  Built by hand."
- Numbers that matter (tracker counts, prices) get tabular figures
  and the gold treatment, once per view at most.

## 4. Component styling

- Rules over boxes: separate sections with hairlines (`--rule`),
  not shadowed cards. Where a card is unavoidable, 1px rule border,
  no shadow, small radius.
- Buttons: solid ledger green with white text for the one primary
  action; text links with 1px underline (2px on hover) for the rest.
- Focus: 3px gold outline, 3px offset, always visible. Never remove.
- Skip link present on every page.

## 5. Layout principles

- Reading column max 48rem, 1.5rem gutters. Long-form first.
- Serial position: the most important offer or proof first, the
  booking call last. Never end a page on small print (peak-end rule).
- Pareto: most visitors want two or three things (what is this, is
  it credible, how do I act). Put those above the fold.
- New content replaces something; pages do not grow by accretion
  (Parkinson's law).

## 6. Depth and elevation

Flat. Depth comes from bands and rules, not shadows. No blur,
no glass, no layered translucency.

## 7. Do's and don'ts

Do: keep keyword-rich copy (SEO is a design requirement here);
state counts and dates plainly; link sister pages with short
"/" addresses; British English.

Don't: purple/blue AI gradients; identical card grids; emoji as
icons; "no tracking" claims (the site loads GoatCounter); trim
descriptions for brevity alone; github.io addresses in links.

## 8. Responsive behaviour

Single column under ~40rem; nav collapses to text links; tables
(the trackers) scroll horizontally inside their region rather than
shrinking text. Respect `prefers-reduced-motion` and
`prefers-color-scheme` (dark tokens already defined).

## 9. Agent prompt guide

When asked to build or change a page: use the tokens above, check
the result against the 20 UX laws in AGENTS.md, end the page on the
booking call or the strongest proof point, and keep the colophon.
If a change would need a new colour, font or shadow, stop and ask.
