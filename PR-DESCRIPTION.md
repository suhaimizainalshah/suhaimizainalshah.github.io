# Home page refinement: the live sky, the gold dot, quieter chrome

## What changes
- **A live night sky behind the title:** London's when it is dark there, Singapore's when it is dark there instead, and the city closer to dark otherwise. Real star positions (d3-celestial, BSD licence, credited in the footer), updated each minute. No location is asked for and nothing is sent anywhere.
- **The gold dot of be·nar as the signature:** it glows once as the page opens, replaces the all-caps labels above section headings, and lights up (a gold ring and line that fade) as each heading scrolls into view.
- **A sky panel in the footer:** the quote, which city is showing, a button to see the other city's sky, and glow and animation settings remembered on the visitor's device.
- **Malay star names, confirmed by a native speaker:** whenever one is well above the horizon, the footnote names Orion (Belantik or Waluku, with its belt, Bintang Tiga), Scorpius (Bintang Kala) or the Big Dipper (Bintang Biduk, the seven brightest stars of Ursa Major).
- **The quote, credited accurately:** the words are Martin Luther King Jr.'s ("I've Been to the Mountaintop", Memphis, 3 April 1968); a short note traces the idea through Charles A. Beard (1909) to Thomas Carlyle (*Past and Present*, 1843), and says plainly that the common attribution to Emerson has no evidence. Source: Quote Investigator, "The Eternal Stars Shine Out Again, So Soon As It Is Dark Enough" (19 January 2015).
- **One style for crediting sources, shared with the Advisory site:** state what is documented, show where an idea really came from, and say plainly what is unproven.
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
