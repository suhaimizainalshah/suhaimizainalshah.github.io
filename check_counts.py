#!/usr/bin/env python3
"""Check every live number on aibenar.dev against the data it describes.

  python3 check_counts.py           check the pages in this repository
  python3 check_counts.py --sites   also check the advisory page and the tracker READMEs
  python3 check_counts.py --write   correct the pages in this repository

Counts come from the trackers' published data and Naik's public library.
Dated blog posts are left out: they keep the numbers that were true that day.
Add a line to PAGES whenever a page starts to repeat a count.
"""
import datetime, json, pathlib, re, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
RAW = "https://raw.githubusercontent.com/suhaimizainalshah"
NAIK = "https://naik.suhaimizainalshah.workers.dev"
N = r"(\d+)"

# (file, pattern with one group per number, the counts those numbers must equal)
PAGES = [
    ("index.html", rf"<strong>{N}</strong><span>tracker records</span>", ["total"]),
    ("index.html", rf"<strong>{N}</strong><span>tracker records across three trackers</span>", ["total"]),
    ("index.html", rf"<strong>{N}</strong><span>approved documents in Naik's library</span>", ["naik"]),
    ("index.html", rf'(?s)>ASEAN AI Governance and Safety Tracker</a>(?:(?!</tr>).)*?"Incidents">{N}<(?:(?!</tr>).)*?"Responses">{N}<(?:(?!</tr>).)*?"Instruments">{N}<', ["asean_inc", "asean_res", "asean_ins"]),
    ("index.html", rf'(?s)>EU AI Governance and Safety Tracker</a>(?:(?!</tr>).)*?"Incidents">{N}<(?:(?!</tr>).)*?"Responses">{N}<(?:(?!</tr>).)*?"Instruments">{N}<', ["eu_inc", "eu_res", "eu_ins"]),
    ("index.html", rf'data-label="Records">{N} records<', ["menat"]),
    ("llms.txt", rf"ASEAN-AI-Governance-Tracker/\): {N} incidents, {N} official responses, {N} instruments", ["asean_inc", "asean_res", "asean_ins"]),
    ("llms.txt", rf"EU-AI-Governance-Tracker/\): {N} incidents, {N} official responses, {N} instruments", ["eu_inc", "eu_res", "eu_ins"]),
    ("llms.txt", rf"MENAT-AI-Governance-Tracker/\): {N} records across {N} jurisdictions", ["menat", "menat_places"]),
    ("portfolio/index.html", rf"ASEAN AI Governance and Safety Tracker</a>: {N} incidents, {N} official responses and {N} instruments", ["asean_inc", "asean_res", "asean_ins"]),
    ("portfolio/index.html", rf"EU AI Governance and Safety Tracker</a>: {N} incidents, {N} responses and {N} instruments", ["eu_inc", "eu_res", "eu_ins"]),
    ("portfolio/index.html", rf"MENAT AI Governance and Safety Tracker</a>: {N} records across {N} jurisdictions", ["menat", "menat_places"]),
    ("portfolio/index.html", rf"ASEAN tracker alone records {N} verified incidents", ["asean_inc"]),
    ("benar-tanya/architecture.html", rf'(?s)>ASEAN tracker</span>(?:(?!</button>).)*?{N} incidents &middot; {N} responses &middot; {N} instruments', ["asean_inc", "asean_res", "asean_ins"]),
    ("benar-tanya/architecture.html", rf'(?s)>EU tracker</span>(?:(?!</button>).)*?{N} incidents &middot; {N} responses &middot; {N} instruments', ["eu_inc", "eu_res", "eu_ins"]),
    ("benar-tanya/architecture.html", rf'(?s)>MENAT tracker</span>(?:(?!</button>).)*?{N} records', ["menat"]),
    ("benar-tanya/architecture.html", rf'"ASEAN AI Governance Tracker", "{N} incidents, {N} responses, {N} instruments, backlog {N}', ["asean_inc", "asean_res", "asean_ins", "asean_back"]),
    ("benar-tanya/architecture.html", rf'"EU AI Governance Tracker", "{N} incidents, {N} responses, {N} instruments, backlog {N}', ["eu_inc", "eu_res", "eu_ins", "eu_back"]),
    ("benar-tanya/architecture.html", rf'"MENAT AI Governance Tracker", "{N} records across {N} jurisdictions', ["menat", "menat_places"]),
]
# The date beside the counts. --write moves it only when a number in that file changes.
DATES = {
    "index.html": r"(Counted )\d{1,2} \w+ \d{4}",
    "llms.txt": r"(Counts as of )\d{1,2} \w+ \d{4}",
    "benar-tanya/architecture.html": r"(tracker totals as of )\d{1,2} \w+ \d{4}",
}
SITES = [
    ("AI-Benar-Advisory/main/index.html", rf"follows {N} AI incidents, {N} official responses and {N} instruments across all eleven", ["asean_inc", "asean_res", "asean_ins"]),
    ("AI-Benar-Advisory/main/index.html", rf"follows {N} AI incidents, {N} official responses and {N} instruments across the European", ["eu_inc", "eu_res", "eu_ins"]),
    ("AI-Benar-Advisory/main/index.html", rf"follows {N} records across {N} jurisdictions", ["menat", "menat_places"]),
    ("ASEAN-AI-Governance-Tracker/main/README.md", rf"{N} cases · {N} official responses · {N} policies", ["asean_inc", "asean_res", "asean_ins"]),
    ("EU-AI-Governance-Tracker/main/README.md", rf"{N} incidents · {N} responses · {N} instruments · {N} backlog", ["eu_inc", "eu_res", "eu_ins", "eu_back"]),
    ("MENAT-AI-Governance-Tracker/main/README.md", rf"\*\*{N} records \(", ["menat"]),
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "aibenar-count-check"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def load_counts():
    c = {}
    for key, repo in (("asean", "ASEAN"), ("eu", "EU")):
        d = json.loads(get(f"{RAW}/{repo}-AI-Governance-Tracker/main/data.json"))
        c |= {f"{key}_inc": len(d["incidents"]), f"{key}_res": len(d["responses"]),
              f"{key}_ins": len(d["instruments"]), f"{key}_back": len(d["backlog"])}
    d = json.loads(get(f"{RAW}/MENAT-AI-Governance-Tracker/main/data/tracker.json"))
    c |= {"menat": len(d["records"]), "menat_places": len(d["countries"])}
    c["total"] = sum(c[k] for k in ("asean_inc", "asean_res", "asean_ins", "eu_inc", "eu_res", "eu_ins", "menat"))
    try:  # the published library plus approved shared entries, as the coach joins them
        docs = json.loads(get(f"{NAIK}/data/library.json"))["docs"] + json.loads(get(f"{NAIK}/api/library"))["docs"]
        c["naik"] = len({d["id"] for d in docs if d["status"] == "approved"})
    except Exception as e:
        print(f"::warning::Naik's library could not be read, so its count was not checked ({e})")
    return c


def compare(name, text, pattern, keys, counts):
    """Return the problems found, and the text with its numbers corrected."""
    found = list(re.finditer(pattern, text))
    if len(found) != 1:
        return [f"{name}: expected one match but found {len(found)} for {keys}. Update its line in check_counts.py."], text
    problems, m = [], found[0]
    for i in range(len(keys), 0, -1):  # from the right, so positions stay true
        key = keys[i - 1]
        if key in counts and int(m[i]) != counts[key]:
            problems.append(f"{name}: {key} says {m[i]}, the data says {counts[key]}")
            text = text[:m.start(i)] + str(counts[key]) + text[m.end(i):]
    return problems, text


def main():
    write, sites = "--write" in sys.argv, "--sites" in sys.argv
    counts, problems = load_counts(), []
    print("Counts from the data:", ", ".join(f"{k} {v}" for k, v in counts.items()))
    for name in dict.fromkeys(p[0] for p in PAGES):
        path = ROOT / name
        before = text = path.read_text(encoding="utf-8")
        for _, pattern, keys in (p for p in PAGES if p[0] == name):
            found, text = compare(name, text, pattern, keys, counts)
            problems += found
        if write and text != before:
            if name in DATES:
                t = datetime.date.today()
                text = re.sub(DATES[name], rf"\g<1>{t.day} {t:%B %Y}", text)
            path.write_text(text, encoding="utf-8")
            print("Corrected", name)
    if sites:
        for name, pattern, keys in SITES:
            problems += compare(name, get(f"{RAW}/{name}"), pattern, keys, counts)[0]
    for p in problems:
        print(f"::error::{p}")
    if problems and write:
        print("Run the check again to confirm the corrections.")
    print("Every number matches." if not problems else f"{len(problems)} problem(s) found.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
