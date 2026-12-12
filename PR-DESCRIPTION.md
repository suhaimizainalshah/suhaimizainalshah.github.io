# Home page refinement: the live sky, the gold dot, quieter chrome

## What changes
- **A live night sky behind the title:** London's when it is dark there, Singapore's when it is dark there instead, and the city closer to dark otherwise. Real star positions (d3-celestial, BSD licence, credited in the footer), updated each minute. No location is asked for and nothing is sent anywhere.
- **The gold dot of be·nar as the signature:** it glows once as the page opens, replaces the all-caps labels above section headings, and lights up (a gold ring and line that fade) as each heading scrolls into view.
- **A sky panel in the footer:** the quote (Martin Luther King Jr., 1968, after Thomas Carlyle), which city is showing, a button to see the other city's sky, and glow and animation settings remembered on the visitor's device.
- **Quieter chrome:** no all-caps labels, no arrows on buttons, full borders instead of a side bar on tool cards, a drawn icon for external links, sentence-case badges.
- **Clearer tracker and research lists:** names as headings, numbers as data, links as actions.
- **An extended palette:** ledger deep, sea glass and brass mist alongside ledger green and gold.

## Files
- `index.html`: the refined home page (styles inline, as before)
- `assets/sky.js`: draws the sky and runs the sky panel
- `assets/sky-data.js`: star positions and constellation lines (28 KB, loads after the page)
- `assets/sky-data-LICENSE.txt`: the star data's BSD licence

## Checked
No script errors or missing files; the sky draws in light and dark; GoatCounter counting unchanged; no WCAG 2 A or AA issues found by axe; no sideways scrolling on a 390 px phone; reduced-motion preference respected (animation starts off).
