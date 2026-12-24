"""Builds the blog and the site maps for aibenar.dev.  Run:  python3 build.py

Reads  posts/*.md  (one file per post) and the PAGES list below, and writes:
  blog/index.html, blog/<slug>/index.html, blog/feed.xml   the blog and its RSS feed
  sitemap/index.html                                        the site map for people
  sitemap.xml                                               the site map for search engines (robots.txt points to it)
The output depends only on the inputs (no build date), so building twice gives the same files.

A post starts with a few lines of details between --- lines, then the text in Markdown:
    ---
    title: What Vietnam's AI law grace period means
    date: 2026-12-04
    summary: One sentence, shown in the blog list and when the post is shared.
    ---
    Paragraphs, ## headings, - lists, > quotes, **bold**, *italic*, [links](https://example.org) and `code`.
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
SITE = "https://aibenar.dev"

# Every page on aibenar.dev worth finding: (group, title, path or full address, description, in sitemap.xml?)
PAGES = [
    ("AI Benar", "Home", "/", "Independent AI governance research, practical compliance guidance and private, on-device tools, from London.", True),
    ("AI Benar", "Blog", "/blog/", "Notes on AI governance and safety, the trackers and the tools.", True),
    ("AI Benar", "AI Governance Portfolio", "/portfolio/", "Governing AI in practice: five real pieces of work, mapped to NIST AI RMF, ISO/IEC 42001 and the EU AI Act.", True),
    ("AI Benar", "Follow new posts", "/blog/subscribe/", "How to follow the blog in a feed reader.", True),
    ("AI Benar", "Site map", "/sitemap/", "Every page on aibenar.dev, and what each one is for.", True),
    ("AI Benar", "Benar Tanya: how it works", "/benar-tanya/architecture.html", "How a question travels from an app, through the server, to the trackers' verified records, and what happens when there is no answer.", True),
    ("Advisory", "AI Benar Advisory", "/AI-Benar-Advisory/", "Practical AI, data protection and security compliance across Europe, Asia and the Arab Gulf, in English, Malay and Bahasa Indonesia.", True),
    ("Advisory", "AI Hakikat: Article 50 label maker", "/AI-Benar-Advisory/tools/article-50-labelling-helper.html", "A free helper for the EU AI Act's transparency labels for AI-generated content.", True),
    ("Advisory", "Privacy notice", "/AI-Benar-Advisory/privacy.html", "How the advisory site handles information.", True),
    ("Advisory", "Trust and security", "/AI-Benar-Advisory/trust.html", "How client information is protected, how AI is used, and which certifications are held.", True),
    ("Advisory", "AI Benar crosswalk (beta)", "/AI-Benar-Advisory/crosswalk.html", "The EU AI Act’s high-risk obligations mapped to the NIST AI Risk Management Framework. Dated, and not legal advice.", True),
    ("Governance trackers", "ASEAN AI Governance and Safety Tracker", "/ASEAN-AI-Governance-Tracker/", "AI incidents, official responses and policies across all eleven ASEAN members, with AI safety and compute. Updated weekly.", True),
    ("Governance trackers", "EU AI Governance and Safety Tracker", "/EU-AI-Governance-Tracker/", "Incidents, official responses, AI Act implementation and market surveillance across the EU and its 27 member states, with AI safety and compute. Updated every two weeks.", True),
    ("Governance trackers", "MENAT AI Governance and Safety Tracker", "/MENAT-AI-Governance-Tracker/", "Laws, drafts, strategies, new institutions, computing deals and incidents across 20 jurisdictions in the Middle East, North Africa and Türkiye. Updated monthly.", True),
    ("Governance trackers", "How the trackers are made", "/methodology/", "What the ASEAN, EU and MENAT trackers include, their source standards, update cadence, corrections and how to cite them.", True),
    ("Governance trackers", "ASEAN AI Governance Atlas", "/ASEAN-AI-Governance-Atlas/", "An archived 2021–2025 map of AI readiness, milestones, incidents and hazards across ASEAN. Not updated: use the ASEAN tracker for current records.", True),
    ("Web tools", "Little Light Lit", "/little-light-lit/", "Free creative studios for photos, designs, video, audio, animation, lessons, presentations, 360° media and 3D.", True),
    ("Web tools", "If Leaves Weave", "/if-leaves-weave/", "Free, private tools for documents, plans and people, including PDF editing and redaction in the browser.", True),
    ("Web tools", "Brain Boost Timer (BBT)", "/brain-boost-timer/", "A break reminder, class timer and name picker.", True),
    ("Web tools", "AI Asli classroom", "/ai-asli/classroom/", "Classroom materials for checking AI-generated text, images and video.", True),
    ("Chrome extensions", "AI Benar: privacy, AI law and security checker", "https://chromewebstore.google.com/detail/ai-benar-privacy-ai-law-a/oeoohlpbkfhncnpbcdkkiefdfdajjicb?hl=en-GB", "In the Chrome Web Store.", False),
    ("Chrome extensions", "AI Asli: AI text, image and video checker", "https://chromewebstore.google.com/detail/ai-asli-ai-text-image-and/gomiedpedkekedjfefelaonelhodflhl?hl=en-GB", "In the Chrome Web Store.", False),
    ("Chrome extensions", "Brain Boost Timer (BBT)", "https://chromewebstore.google.com/detail/brain-boost-timer-break-r/dlhhpenmepcfolhnelppelopdfkiahfk?hl=en-GB", "In the Chrome Web Store.", False),
    ("Chrome extensions", "Lassolve: screenshots, screen recording, design inspector and media finder", "https://chromewebstore.google.com/detail/lassolve-screenshot-scree/fkaeegkkefahjmlfgcfgdifefamheaoc?hl=en-GB", "In the Chrome Web Store.", False),
    ("Chrome extensions", "AI Jawab: questionnaire answers", "/ai-jawab/", "Answer security, privacy and AI questionnaires from your own approved answers, on your device. In the Chrome Web Store.", True),
    ("Chrome extensions", "Kutipat: private web data scraper", "https://chromewebstore.google.com/detail/kutipat-private-web-data/ffoaajjgmcmbacddabcfkfdmoaadlkhb?hl=en-GB", "In the Chrome Web Store.", False),
    ("Source code", "All projects on GitHub", "https://github.com/suhaimizainalshah", "Every site and tool is open source.", False),
]
ARCHIVED = {"/ASEAN-AI-Governance-Atlas/"}

TEMPLATE = (ROOT / "templates" / "page.html").read_text(encoding="utf-8")
HEADER = (ROOT / "templates" / "header.html").read_text(encoding="utf-8")


def page(path, title, description, body, og_type="website", og_title=None, blog=False, extra_head=""):
    head = HEADER.replace("{blog_current}", ' aria-current="page"' if blog else "")
    out = TEMPLATE
    for k, v in {"{title}": html.escape(title), "{description}": html.escape(description), "{path}": path, "{og_type}": og_type,
                 "{og_title}": html.escape(og_title or title), "{header}": head, "{body}": body, "{extra_head}": extra_head}.items():
        out = out.replace(k, v)
    return out


# ---- a small, safe Markdown subset ----
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*([^*]+)\*(?![*\w])", r"<em>\1</em>", t)

    def image(m):
        alt, src = m.group(1), m.group(2)
        if not re.match(r"^(https?://|/)", src):
            raise ValueError(f"unsafe image: {src}")
        attr = alt.replace('"', "&quot;")
        return f'<figure><img src="{src}" alt="{attr}"><figcaption>{alt}</figcaption></figure>'
    t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", image, t)

    def link(m):
        text, url = m.group(1), m.group(2)
        if not re.match(r"^(https?://|/|#|mailto:)", url):
            raise ValueError(f"unsafe link: {url}")
        if url.startswith("http") and not url.startswith(SITE):
            return (f'<a href="{url}" target="_blank" rel="noopener noreferrer">{text}<span class="ext" aria-hidden="true">↗</span>'
                    f'<span class="sr">(opens in a new tab)</span></a>')
        return f'<a href="{url}">{text}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)


def markdown(md):
    out, para, items, quote, table = [], [], [], [], []

    def render_table(rows):
        def cells(line):
            return [c.strip() for c in line.strip().strip("|").split("|")]
        def is_sep(line):
            cs = cells(line)
            return len(cs) >= 1 and all(re.fullmatch(r":?-{3,}:?", c) for c in cs)
        if len(rows) < 2 or not is_sep(rows[1]):
            return "<p>" + inline(" ".join(rows)) + "</p>"
        head = cells(rows[0])
        h = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
        for r in rows[2:]:
            h += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells(r)) + "</tr>"
        return h + "</tbody></table>"

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>"); para.clear()
        if items:
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>"); items.clear()
        if quote:
            out.append("<blockquote><p>" + inline(" ".join(quote)) + "</p></blockquote>"); quote.clear()
        if table:
            out.append(render_table(table)); table.clear()
    for line in md.splitlines():
        s = line.strip()
        if not s:
            flush(); continue
        if s.startswith("|"):
            if para or items or quote:
                flush()
            table.append(s); continue
        if table:
            flush()
        m = re.match(r"^(#{2,3})\s+(.*)", s)
        if m:
            flush(); n = len(m.group(1)); out.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); continue
        if s.startswith(("- ", "* ")):
            if para or quote:
                flush()
            items.append(s[2:]); continue
        if s.startswith(">"):
            if para or items:
                flush()
            quote.append(s.lstrip("> ")); continue
        if items or quote:
            flush()
        para.append(s)
    flush()
    return "\n".join(out)


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def long_date(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MONTHS[int(m) - 1]} {y}"


def read_posts():
    posts, errors = [], []
    for f in sorted((ROOT / "posts").glob("*.md")):
        text = f.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
        if not m:
            errors.append(f"{f.name}: starts without the --- details block"); continue
        meta = dict(re.findall(r"^(\w+):\s*(.+)$", m.group(1), re.M))
        for k, v in meta.items():
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            meta[k] = v
        for k in ("title", "date", "summary"):
            if not meta.get(k):
                errors.append(f"{f.name}: missing {k}")
        if meta.get("date") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta["date"]):
            errors.append(f"{f.name}: date must be YYYY-MM-DD")
        slug = meta.get("slug") or re.sub(r"[^a-z0-9]+", "-", f.stem.lower()).strip("-")
        if not re.fullmatch(r"[a-z0-9-]{3,80}", slug):
            errors.append(f"{f.name}: the address (slug) may use only a-z, 0-9 and hyphens")
        if "'" in meta.get("title", "") + meta.get("summary", ""):
            errors.append(f"{f.name}: use a typographic apostrophe (’) in the title and summary")
        try:
            body = markdown(m.group(2))
        except ValueError as e:
            errors.append(f"{f.name}: {e}"); continue
        if meta.get("draft", "").lower() in ("yes", "true"):
            continue                                       # a draft is checked, but not published
        posts.append({**meta, "slug": slug, "body": body, "path": f"/blog/{slug}/"})
    if len({p["slug"] for p in posts}) != len(posts):
        errors.append("two posts have the same address (slug)")
    return sorted(posts, key=lambda p: (p["date"], p["slug"]), reverse=True), errors


def build():
    posts, errors = read_posts()
    if errors:
        print("\n".join(errors)); sys.exit("Build stopped: fix the problems above, then run python3 build.py again.")
    # each post
    for p in posts:
        body = (f'<article class="post"><p class="eyebrow">Blog</p><h1 class="post-title">{html.escape(p["title"])}</h1>'
                f'<p class="meta"><time datetime="{p["date"]}">{long_date(p["date"])}</time></p>\n{p["body"]}\n'
                f'<p class="meta"><a href="/blog/">More posts</a></p></article>')
        d = ROOT / "blog" / p["slug"]
        d.mkdir(parents=True, exist_ok=True)
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
              "description": p["summary"], "datePublished": p["date"], "inLanguage": "en-GB",
              "url": SITE + p["path"], "mainEntityOfPage": SITE + p["path"],
              "image": SITE + "/share.png",
              "author": {"@type": "Person", "name": "Suhaimi Bin Zainal Shah", "url": SITE + "/#person"},
              "publisher": {"@type": "Organization", "name": "AI Benar Advisory", "url": SITE + "/",
                            "logo": {"@type": "ImageObject", "url": SITE + "/favicon.svg"}}}
        extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
        seo_title = p.get("seo_title") or (p["title"] + " | AI Benar")
        seo_description = p.get("seo_description") or p["summary"]
        (d / "index.html").write_text(page(p["path"], seo_title, seo_description, body, "article", p.get("seo_title") or p["title"], blog=True, extra_head=extra), encoding="utf-8")
    # the blog's front page
    items = "".join(f'<li><a class="title-link" href="{p["path"]}">{html.escape(p["title"])}</a>'
                    f'<p class="meta"><time datetime="{p["date"]}">{long_date(p["date"])}</time></p><p>{html.escape(p["summary"])}</p></li>' for p in posts)
    body = ('<div class="page-head"><p class="eyebrow">Notes</p><h1>Blog</h1><p class="intro">Notes on AI governance and safety, what the trackers '
            'are finding, and the tools. <a href="/blog/subscribe/">Follow new posts</a> in a feed reader.</p></div>'
            + (f'<ul class="post-list">{items}</ul>' if posts else '<p>The first post is coming soon.</p>'))
    (ROOT / "blog").mkdir(exist_ok=True)
    (ROOT / "blog" / "index.html").write_text(page("/blog/", "AI Governance Blog | EU AI Act and ASEAN Notes", "Plain-English notes on the EU AI Act, ASEAN AI governance and AI tools, with sources you can check: Article 50 labelling, chatbot disclosure, tracker findings.", body, blog=True), encoding="utf-8")
    # a page for people: what a feed is and how to follow it. Browsers show the feed file itself as raw code, so visible links come here.
    feed = SITE + "/blog/feed.xml"
    sub = ('<div class="page-head"><p class="eyebrow">Blog</p><h1>Follow new posts</h1><p class="intro">Get each new post as soon as it is '
           'published, in a feed reader app, with no email sign-up and nothing to share about yourself.</p></div>'
           '<div class="post"><h2>How it works</h2><p>A feed reader collects new posts from the sites you follow in one place. '
           'Popular free ones include Inoreader and NetNewsWire. Copy this address into your reader’s “add” or “follow” box:</p>'
           f'<p><code style="font-size:1rem;padding:.45rem .65rem;border:1px solid var(--line,#dbe2dd);border-radius:8px;display:inline-block;overflow-wrap:anywhere">{feed}</code></p>'
           f'<p>Or follow in one step: <a href="https://www.inoreader.com/feed/{quote(feed, safe='')}">follow in Inoreader</a>.</p>'
           '<p>In Inoreader, choose <strong>Add new \u2192 Website</strong> \u2014 not \u201cWeb feed\u201d, which is for pages without RSS \u2014 paste the address above, then click <strong>Follow</strong>.</p>'
           '<h2>What you will get</h2><p>A short note when a post goes up: on AI law and governance, what the trackers are finding, and new tools. '
           'New posts appear from time to time, and nothing else is ever sent.</p>'
           '<p class="meta"><a href="/blog/">Back to the blog</a></p></div>')
    (ROOT / "blog" / "subscribe").mkdir(parents=True, exist_ok=True)
    (ROOT / "blog" / "subscribe" / "index.html").write_text(page("/blog/subscribe/", "Follow New AI Benar Posts by RSS Feed | AI Benar", "Follow new AI Benar posts on AI governance, the EU AI Act and the trackers in any feed reader. One address to copy, and no email sign-up needed.", sub, blog=True), encoding="utf-8")
    # RSS (for feed readers; people are sent to /blog/subscribe/ instead)
    rss_items = "".join(f"<item><title>{html.escape(p['title'])}</title><link>{SITE}{p['path']}</link><guid isPermaLink=\"true\">{SITE}{p['path']}</guid>"
                        f"<pubDate>{rfc822(p['date'])}</pubDate><description>{html.escape(p['summary'])}</description></item>" for p in posts)
    (ROOT / "blog" / "feed.xml").write_text('<?xml version="1.0" encoding="utf-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
                                            f'<atom:link href="{SITE}/blog/feed.xml" rel="self" type="application/rss+xml"/><title>AI Benar blog</title><link>{SITE}/blog/</link><description>Notes on AI governance and safety, the trackers and the tools.</description>'
                                            f'<language>en-gb</language><image><url>{SITE}/blog-logo.png</url><title>AI Benar blog</title><link>{SITE}/blog/</link><width>144</width><height>144</height></image>{rss_items}</channel></rss>\n', encoding="utf-8")
    # the site map for people
    groups = {}
    for g, title, where, desc, _ in PAGES:
        groups.setdefault(g, []).append((title, where, desc))
    if posts:
        groups["AI Benar"].insert(2, ("Latest post: " + posts[0]["title"], posts[0]["path"], posts[0]["summary"]))
    parts = []
    for g, rows in groups.items():
        lis = []
        for title, where, desc in rows:
            ext = where.startswith("http")
            a = (f'<a href="{where}" target="_blank" rel="noopener noreferrer">{html.escape(title)}<span class="ext" aria-hidden="true">↗</span><span class="sr">(opens in a new tab)</span></a>'
                 if ext else f'<a href="{where}">{html.escape(title)}</a>')
            tag = '<span class="tag-archived">Archived</span>' if where in ARCHIVED else ""
            lis.append(f"<li>{a}{tag}<p>{html.escape(desc)}</p></li>")
        gid = re.sub(r"[^a-z]+", "-", g.lower()).strip("-")
        parts.append(f'<section class="map-group" aria-labelledby="g-{gid}"><h2 id="g-{gid}">{html.escape(g)}</h2><ul class="map-list">{"".join(lis)}</ul></section>')
    body = ('<div class="page-head"><p class="eyebrow">Find your way</p><h1>Site map</h1><p class="intro">Every page on aibenar.dev, and what each one is for.</p></div>'
            + "".join(parts))
    (ROOT / "sitemap").mkdir(exist_ok=True)
    (ROOT / "sitemap" / "index.html").write_text(page("/sitemap/", "Site map | AI Benar", "Every page on aibenar.dev, and what each one is for.", body, extra_head='<meta name="robots" content="noindex, follow">'), encoding="utf-8")
    # the site map for search engines: only pages on aibenar.dev
    urls = [SITE + where for _, _, where, _, inxml in PAGES if inxml] + [SITE + p["path"] for p in posts]
    lastmod = {SITE + p["path"]: p["date"] for p in posts}
    lastmod[SITE + "/"] = "2026-12-24"
    lastmod[SITE + "/portfolio/"] = "2026-12-24"
    if posts:
        lastmod[SITE + "/blog/"] = max(p["date"] for p in posts)
    xml = "".join(f"<url><loc>{html.escape(u)}</loc>" + (f"<lastmod>{lastmod[u]}</lastmod>" if u in lastmod else "") + "</url>" for u in urls)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + xml + "</urlset>\n", encoding="utf-8")
    print(f"built: {len(posts)} post(s), blog index, RSS feed, site map ({sum(len(r) for r in groups.values())} entries), sitemap.xml ({len(urls)} addresses)")


def rfc822(d):
    import datetime
    y, m, dd = map(int, d.split("-"))
    day = datetime.date(y, m, dd)
    days, months = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    return f"{days[day.weekday()]}, {dd:02d} {months[m - 1]} {y} 09:00:00 +0000"      # the same in any language setting


if __name__ == "__main__":
    build()
