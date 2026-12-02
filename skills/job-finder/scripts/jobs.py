#!/usr/bin/env python3
"""
jobs.py - find real job postings from free, public sources. No accounts, no API keys, nothing to install.

  python3 jobs.py search "data analyst, business analyst" [--days 30] [--remote-only] [--out jobs.csv]
  python3 jobs.py company stripe notion figma "product manager" [--out jobs.csv]
  python3 jobs.py company https://jobs.lever.co/acme https://boards.greenhouse.io/acme "designer"

search   Remote-friendly boards with public feeds: Remotive, Remote OK, Himalayas, We Work Remotely,
         Arbeitnow (Europe) and the monthly Hacker News "Who is hiring?" thread.
company  The careers pages of companies you name. Works for companies that use Greenhouse, Lever or Ashby
         (most startups and scale-ups). Give the company's short name or its careers link.

Keywords: commas mean OR. Every word of a phrase must appear in the job title.
  "data analyst, reporting"  ->  titles with (data AND analyst) OR (reporting)

Output: JSON summary on screen, and every match in a CSV (default jobs.csv) that opens in Google Sheets or Excel.
For personal job hunting only. Run a search a few times a day at most (Remotive asks for no more than 4 calls a day).
Don't republish these listings anywhere: the boards' terms forbid it. Every row keeps its source and original link.
"""
import csv
import email.utils
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

UA = "job-search-skills/1.0 (+https://github.com/Arsh-Singh1/job-search-skills)"
MAX_BYTES = 25 * 1024 * 1024


class JobsError(Exception):
    pass


def out(obj):
    print(json.dumps(obj, indent=2, ensure_ascii=False))


def arg_value(args, flag, default):
    if flag in args:
        i = args.index(flag)
        if i + 1 >= len(args):
            raise JobsError(f"{flag} needs a value, e.g. {flag} {default}")
        val = args[i + 1]
        del args[i:i + 2]
        return val
    return default


def arg_flag(args, flag):
    if flag in args:
        args.remove(flag)
        return True
    return False


def fetch(url, raw=False, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json, text/xml, */*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read(MAX_BYTES).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return None, f"HTTP {e.code}"
    except Exception as e:  # network, timeout, TLS
        return None, type(e).__name__
    if raw:
        return body, None
    try:
        return json.loads(body), None
    except json.JSONDecodeError:
        return None, "not JSON"


def text(s, n=None):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s or ""))
    s = re.sub(r"\s+", " ", s).strip()
    return s[:n] if n else s


def parse_date(v):
    if v in (None, ""):
        return None
    try:
        if isinstance(v, (int, float)):
            return datetime.fromtimestamp(v / 1000 if v > 1e11 else v, timezone.utc)
        v = str(v).strip()
        if re.match(r"^\d{10,13}$", v):
            return parse_date(int(v))
        m = re.match(r"^(\d{4}-\d{2}-\d{2})(?:[T ](\d{2}:\d{2}(?::\d{2})?)(?:\.\d+)?)?\s*(Z|[+-]\d{2}:?\d{2})?", v)
        if m:
            d = datetime.fromisoformat(m.group(1) + ("T" + m.group(2) if m.group(2) else ""))
            tz = m.group(3)
            if tz and tz != "Z":
                sign = 1 if tz[0] == "+" else -1
                hh, mm = int(tz[1:3]), int(tz[-2:])
                return d.replace(tzinfo=timezone(sign * timedelta(hours=hh, minutes=mm)))
            return d.replace(tzinfo=timezone.utc)
        d = email.utils.parsedate_to_datetime(v)  # RSS dates, including GMT/UTC names
        return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except (ValueError, OverflowError, TypeError, IndexError):
        return None


SALARY_RX = re.compile(r"((?:[$€£]|USD|CAD|EUR|GBP|AUD|INR)\s?\d[\d,.]*\s?[kK]?\s?(?:-|–|to)\s?(?:[$€£]|USD|CAD|EUR|GBP|AUD|INR)?\s?\d[\d,.]*\s?[kK]?(?:\s?(?:USD|CAD|EUR|GBP|AUD|INR))?)")


def job(source, company, title, url, location, posted=None, desc="", salary="", remote=None):
    if not salary:
        m = SALARY_RX.search(text(desc))
        salary = m.group(1) if m else ""
    return {
        "source": source,
        "company": text(company, 120),
        "title": text(title, 200),
        "location": text(location, 200) or ("Remote" if remote else ""),
        "remote": "yes" if remote else ("yes" if re.search(r"(?<!no )(?<!not )\b(remote|anywhere|worldwide)\b", location or "", re.I)
                                        and not re.search(r"onsite only|on-site only|no remote", location or "", re.I) else ""),
        "salary": salary or "",
        "posted": posted.date().isoformat() if posted else "",
        "url": url or "",
        "summary": text(desc, 1200),
        "_date": posted,
    }


def money(lo, hi, cur="USD"):
    lo, hi = (lo or None), (hi or None)
    if not lo and not hi:
        return ""
    f = lambda x: f"{int(x):,}" if isinstance(x, (int, float)) else str(x)
    return f"{cur or ''} {f(lo) if lo else ''}{' - ' if lo and hi else ''}{f(hi) if hi else ''}".strip()


# ---------- boards ----------

def remotive():
    d, err = fetch("https://remotive.com/api/remote-jobs")
    if err:
        return [], err
    return [job("Remotive", j.get("company_name"), j.get("title"), j.get("url"), j.get("candidate_required_location"),
                parse_date(j.get("publication_date")), j.get("description"), j.get("salary"), True)
            for j in (d or {}).get("jobs", [])], None


def remoteok():
    d, err = fetch("https://remoteok.com/api")
    if err:
        return [], err
    return [job("Remote OK", j.get("company"), j.get("position"), j.get("url"), j.get("location") or "Worldwide",
                parse_date(j.get("date")), j.get("description"), money(j.get("salary_min"), j.get("salary_max")), True)
            for j in (d or [])[1:] if isinstance(j, dict)], None


def himalayas():
    rows, err = [], None
    for offset in range(0, 200, 20):
        d, err = fetch(f"https://himalayas.app/jobs/api?limit=20&offset={offset}")
        jobs = (d or {}).get("jobs", [])
        for j in jobs:
            rows.append(job("Himalayas", j.get("companyName"), j.get("title"), j.get("applicationLink"),
                            ", ".join(j.get("locationRestrictions") or []) or "Worldwide", parse_date(j.get("pubDate")),
                            j.get("excerpt") or j.get("description"),
                            money(j.get("minSalary"), j.get("maxSalary"), j.get("currency")), True))
        if len(jobs) < 20:
            break
    return rows, (err if not rows else None)


def wwr():
    raw, err = fetch("https://weworkremotely.com/remote-jobs.rss", raw=True)
    if err:
        return [], err
    rows = []
    try:
        for it in ET.fromstring(raw).iter("item"):
            g = lambda k: (it.findtext(k) or "").strip()
            company, _, title = g("title").partition(": ")
            rows.append(job("We Work Remotely", company, title or company, g("link"), g("region") or "Remote",
                            parse_date(g("pubDate")), g("description"), "", True))
    except ET.ParseError:
        return [], "bad feed"
    return rows, None


def arbeitnow():
    rows, err = [], None
    for page in (1, 2, 3):
        d, err = fetch(f"https://www.arbeitnow.com/api/job-board-api?page={page}")
        for j in (d or {}).get("data", []):
            rows.append(job("Arbeitnow", j.get("company_name"), j.get("title"), j.get("url"), j.get("location"),
                            parse_date(j.get("created_at")), j.get("description"), "", j.get("remote")))
        if not d:
            break
    return rows, (err if not rows else None)


def hn():
    s, err = fetch("https://hn.algolia.com/api/v1/search_by_date?tags=story,author_whoishiring&hitsPerPage=5")
    if err:
        return [], err
    story = next((h for h in (s or {}).get("hits", []) if "who is hiring" in (h.get("title") or "").lower()), None)
    if not story:
        return [], "no thread"
    t, err = fetch(f"https://hn.algolia.com/api/v1/items/{story['objectID']}", timeout=60)
    rows = []
    for c in (t or {}).get("children", []):
        body = c.get("text") or ""
        first = text(body.split("<p>")[0])
        if "|" not in first:
            continue
        parts = [x.strip() for x in first.split("|")]
        rows.append(job("Hacker News", parts[0], " | ".join(parts[1:]), f"https://news.ycombinator.com/item?id={c['id']}",
                        " | ".join(parts[1:]), parse_date(c.get("created_at")), body, ""))
    return rows, err


BOARDS = {"remotive": remotive, "remoteok": remoteok, "himalayas": himalayas, "wwr": wwr, "arbeitnow": arbeitnow, "hn": hn}


# ---------- company career pages ----------

def ats_target(s):
    """Return list of (ats, slug) to try."""
    s = s.strip().rstrip("/")
    m = re.search(r"(?:boards|job-boards)(?:\.eu)?\.greenhouse\.io/(?:embed/job_board\?for=)?([\w-]+)", s)
    if m:
        return [("greenhouse", m.group(1))]
    m = re.search(r"jobs\.(?:eu\.)?lever\.co/([\w-]+)", s)
    if m:
        return [("lever", m.group(1))]
    m = re.search(r"jobs\.ashbyhq\.com/([\w.-]+)", s)
    if m:
        return [("ashby", m.group(1))]
    if re.match(r"^[\w.-]{2,60}$", s):
        slug = s.lower()
        return [("greenhouse", slug), ("lever", slug), ("ashby", slug)]
    raise JobsError(f"'{s}' isn't a company short name or a Greenhouse, Lever or Ashby careers link.")


def from_ats(ats, slug):
    q = urllib.parse.quote(slug)
    if ats == "greenhouse":
        d, err = fetch(f"https://boards-api.greenhouse.io/v1/boards/{q}/jobs?content=true")
        name = (j.get("company_name") for j in (d or {}).get("jobs", [])) if d else iter(())
        cname = next((n for n in name if n), slug)
        return [job(f"{slug} (Greenhouse)", j.get("company_name") or cname, j.get("title"), j.get("absolute_url"),
                    (j.get("location") or {}).get("name"),
                    parse_date(j.get("first_published") or j.get("updated_at")), html.unescape(j.get("content") or ""))
                for j in (d or {}).get("jobs", [])] if d else None
    if ats == "lever":
        d, err = fetch(f"https://api.lever.co/v0/postings/{q}?mode=json")
        if not isinstance(d, list) or not d:
            return None
        return [job(f"{slug} (Lever)", slug, j.get("text"), j.get("hostedUrl"),
                    f"{(j.get('categories') or {}).get('location') or ''} {j.get('workplaceType') or ''}".strip(),
                    parse_date(j.get("createdAt")), j.get("descriptionPlain") or j.get("description"),
                    money((j.get("salaryRange") or {}).get("min"), (j.get("salaryRange") or {}).get("max"),
                          (j.get("salaryRange") or {}).get("currency")))
                for j in d]
    if ats == "ashby":
        d, err = fetch(f"https://api.ashbyhq.com/posting-api/job-board/{q}?includeCompensation=true")
        if not d or not d.get("jobs"):
            return None
        rows = []
        for j in d["jobs"]:
            comp = (j.get("compensation") or {}).get("compensationTierSummary") or ""
            rows.append(job(f"{slug} (Ashby)", (d.get("organizationName") or slug) if isinstance(d, dict) else slug, j.get("title"), j.get("jobUrl"), j.get("location"),
                            parse_date(j.get("publishedAt")), j.get("descriptionPlain") or j.get("descriptionHtml"),
                            comp, j.get("isRemote")))
        return rows
    return None


def board_name(ats, slug):
    if ats != "greenhouse":
        return ""
    d, _ = fetch(f"https://boards-api.greenhouse.io/v1/boards/{urllib.parse.quote(slug)}")
    return f" (board name: {d['name']})" if isinstance(d, dict) and d.get("name") else ""


# ---------- filtering ----------

STOP = {"of", "the", "and", "for", "a", "an", "&", "to", "in"}


def phrases(q):
    ps = [[w for w in re.sub(r"[^a-z0-9+# ]+", " ", p.lower()).split() if w not in STOP] for p in q.split(",")]
    ps = [p for p in ps if p]
    if not ps:
        raise JobsError("Give at least one job title keyword, like \"data analyst\".")
    return ps


def word_ok(w, words):
    # short words (pm, hr, ai, it, seo) must match exactly; longer ones also match endings (manager -> managers)
    if len(w) < 5:
        return w in words
    return any(x == w or (x.startswith(w) and len(x) - len(w) <= 3) for x in words)


def matches(title, ps):
    words = set(re.sub(r"[^a-z0-9+#]+", " ", (title or "").lower()).split())
    return any(all(word_ok(w, words) for w in p) for p in ps)


def safe_cell(v):
    v = "" if v is None else str(v)
    return "'" + v if v[:1] in ("=", "+", "-", "@", "\t", "\r") else v


def finish(rows, ps, days, remote_only, out_path, notes):
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    seen, keep = set(), []
    for r in rows:
        if not matches(r["title"], ps):
            continue
        if r["_date"] and r["_date"] < cutoff:
            continue
        if remote_only and r["remote"] != "yes":
            continue
        key = (re.sub(r"\W|inc$|ltd$|llc$|gmbh$", "", r["company"].lower()), re.sub(r"\W", "", r["title"].lower()),
               re.sub(r"\W", "", r["location"].lower()))
        if key in seen:
            continue
        seen.add(key)
        keep.append(r)
    keep.sort(key=lambda r: r["_date"] or datetime(1970, 1, 1, tzinfo=timezone.utc), reverse=True)
    cols = ["posted", "company", "title", "location", "remote", "salary", "source", "url", "summary"]
    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows({k: safe_cell(r.get(k)) for k in cols} for r in keep)
    out({"matches": len(keep), "saved_to": out_path, "sources": notes,
         "note": "Postings older than --days, and ones with no date that look stale, should be checked before applying.",
         "first_20": [{k: r[k] for k in ("posted", "company", "title", "location", "salary", "url")} for r in keep[:20]]})


def main():
    args = []
    for a in sys.argv[1:]:  # accept --flag=value as well as --flag value
        if a.startswith("--") and "=" in a:
            args += a.split("=", 1)
        else:
            args.append(a)
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return
    days_s = arg_value(args, "--days", "30")
    if not days_s.isdigit() or not 1 <= int(days_s) <= 365:
        raise JobsError("--days must be a number from 1 to 365.")
    out_path = arg_value(args, "--out", "jobs.csv")
    if not out_path.lower().endswith(".csv") or os.path.dirname(os.path.normpath(out_path)).startswith(".."):
        raise JobsError("--out must be a .csv file name in this folder, like jobs.csv")
    remote_only = arg_flag(args, "--remote-only")
    only = arg_value(args, "--sources", ",".join(BOARDS))
    cmd, rest = args[0], args[1:]

    if cmd == "search":
        if not rest:
            raise JobsError("Give job title keywords in quotes, like: search \"data analyst, business analyst\"")
        ps = phrases(" ".join(rest))
        rows, notes = [], {}
        for name in [s.strip() for s in only.split(",") if s.strip()]:
            if name not in BOARDS:
                raise JobsError(f"Unknown source '{name}'. Choose from: {', '.join(BOARDS)}")
            got, err = BOARDS[name]()
            notes[name] = f"{len(got)} postings" if not err else f"skipped ({err})"
            rows += got
        finish(rows, ps, int(days_s), remote_only, out_path, notes)
    elif cmd == "company":
        if len(rest) < 2:
            raise JobsError("Give one or more company names or careers links, then the keywords last, in quotes.")
        ps = phrases(rest[-1])
        rows, notes = [], {}
        for c in rest[:-1]:
            hits = []
            for ats, slug in ats_target(c):
                found = from_ats(ats, slug)
                if found is not None:
                    hits.append(f"{len(found)} open role{'s' if len(found) != 1 else ''} on {ats}{board_name(ats, slug)}")
                    rows += found
            notes[c] = "; ".join(hits) if hits else "not found on Greenhouse, Lever or Ashby. Check the company's careers page by hand."
            if len(hits) > 1:
                notes[c] += ". More than one board matched this name: check which is the right company (the url column shows each)."
        finish(rows, ps, int(days_s) if any(a.startswith("--days") for a in sys.argv) else 365, remote_only, out_path, notes)
    else:
        raise JobsError(f"Unknown command '{cmd}'. Run: python3 jobs.py --help")


if __name__ == "__main__":
    try:
        main()
    except JobsError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(130)
