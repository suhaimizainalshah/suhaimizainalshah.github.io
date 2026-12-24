# AI Benar Advisory: home page

The front page of AI Benar Advisory. It links to the advisory, the governance trackers and the private, on-device tools, each maintained in its own repository.

**Not a law firm, not legal advice.** AI Benar Advisory provides compliance and governance support, not legal advice. Where a client needs a legal opinion, they should consult a qualified lawyer in the relevant country.

This repository is named **`suhaimizainalshah.github.io`**. When configured with the custom domain `aibenar.dev` (Settings → Pages), every other GitHub Pages site on this account moves under it automatically (for example, `aibenar.dev/ASEAN-AI-Governance-Tracker/`), and existing `github.io` links redirect.

- `index.html`: the home page, linking to the advisory, trackers, Chrome extensions, web tools and source repositories.
- `404.html`: shown for any address that does not exist.
- `share.png`: the picture shown when the page is shared on LinkedIn, WhatsApp or X.
- `favicon.svg`: the AI Benar Advisory tab icon and header mark.
- `.nojekyll`: tells GitHub Pages to publish the files as-is.
- `robots.txt`: lets search engines index every site under aibenar.dev, and points them to `sitemap.xml`. It must live here, at the root: search engines ignore a `robots.txt` inside a project site.
- `sitemap.xml`: the site map for search engines, listing the pages of every site under aibenar.dev. **Generated:** don't edit it by hand.
- `sitemap/`: the site map for people, linked from every site's footer. **Generated.**
- `blog/`: the blog, its posts and its RSS feed (`blog/feed.xml`). **Generated.**
- `posts/`: the blog posts, one Markdown file each. `posts/_TEMPLATE.md.txt` shows the format.
- `templates/`: the page and header shared by the blog and the site map.
- `assets/site.css`: the home page's styles, shared by the blog and the site map.
- `build.py`: builds the blog, the RSS feed and both site maps. Run `python3 build.py` after adding a post or a page.
- `check_counts.py`: checks every live number on the site against the tracker data and Naik's library. Run `python3 check_counts.py --write` after a tracker or library update to correct them.

## Writing a blog post
1. Copy `posts/_TEMPLATE.md.txt` to `posts/YYYY-MM-DD-short-name.md`.
2. Fill in the title, date and one-sentence summary, write the post in Markdown, and delete `draft: yes` when it is ready.
3. Run `python3 build.py`. It checks the post (details, dates, safe links, typographic apostrophes) and stops with a clear message if something is wrong.
4. Commit the new post **and** the rebuilt `blog/`, `sitemap/` and `sitemap.xml`.

## Adding a page or a new site to the site maps
Add one line to the `PAGES` list in `build.py` (group, title, address, one-sentence description, and whether search engines should list it), then run `python3 build.py`. Every new site under aibenar.dev, such as a new tracker, should be added here.

## Why the blog is here, not on the advisory site
Posts will cover the trackers, the tools and policy, not only the consultancy, so one blog at the hub collects everything and every site can link to it. The advisory site links here.

No cookies and no external fonts. Visits are counted anonymously with GoatCounter (`suhaimizs`), which records no personal data.


## How the sites connect
The logo goes to the top of this page. Each tracker's name and logo go back to its own starting view, and its **AI Benar home** link comes back here.
Links to your own sites use short addresses (`/little-light-lit/`), so they work on both github.io and aibenar.dev. Outside sites open in a new tab, marked ↗.

## Licence

The code in this repository is released under the MIT Licence; see [LICENSE](LICENSE). The site text is the author's own words.
