---
name: job-finder
description: AI job search that finds real, current job postings from free public sources (remote job boards, the Hacker News hiring thread, and the careers pages of companies that use Greenhouse, Lever or Ashby), scores each one 0 to 10 against the user's profile with hard rules for location, visa and pay, and saves a ranked list that opens in Google Sheets. Use when the user says "find me jobs", "AI job search", "job finder", "search for jobs", "remote jobs", "which jobs should I apply to", "jobs at [company]" or "job matches".
---

# Job Finder

> **Helper script:** `scripts/jobs.py` is inside this skill's own folder, not the user's project. Find it (often `.claude/skills/job-finder/`, `.agents/skills/job-finder/` or the same under the home folder) and run `python3 <that folder>/scripts/jobs.py ...` (on Windows `python` or `py`). Python standard library only, with no keys or installs. If it fails, ask the user to paste job links or descriptions instead and carry on. Save every output in the user's project folder. If you can't find it, search for this skill's `SKILL.md` (for example `find ~ -path "*job-finder/SKILL.md" 2>/dev/null`) and use that folder.

Most job hunting time is wasted on postings that were never a fit. This skill finds many, then throws most away fast.

## Step 1: Read the profile
Read `job-search-profile.md`. If it doesn't exist, run `job-search-profile` first. You need target titles, locations, work rights and the pay floor.

## Step 2: Search
Turn the target titles into keyword phrases (commas mean OR; every word must be in the title). Include common variants: "data analyst, business analyst, analytics manager".

**Remote-friendly boards** (Remotive, Remote OK, Himalayas, We Work Remotely, Arbeitnow, Hacker News "Who is hiring?"):
```bash
python3 <skill>/scripts/jobs.py search "data analyst, business analyst" --days 30 --out jobs-boards.csv
```
**Companies the user wants** (their careers pages, if they use Greenhouse, Lever or Ashby):
```bash
python3 <skill>/scripts/jobs.py company notion figma https://jobs.lever.co/acme "product designer, designer" --out jobs-companies.csv
```
Ask the user for 10 to 30 dream companies. If a company isn't found, its careers page uses another system: ask the user to paste the links of roles they like. If more than one board matched a name, check from the links which one is the right company.

The free boards are strongest for remote roles and for the US and Europe. For local jobs elsewhere (for example Canada, India, Australia), use the company command plus the country's own job sites (national job banks and local boards) and paste the links.

Big job sites (LinkedIn, Indeed, Glassdoor) don't allow automated searching. Tell the user to set job alerts there with the same keywords and paste any interesting links. You score those the same way.

## Step 3: Score every match (0 to 10)
Read each posting's title, location and summary (open the link for the full text on the top ones). Score fit against the profile, then apply the **hard caps**, which override everything:

| Situation | Max score |
|---|---|
| Needs work rights the user doesn't have, and doesn't offer sponsorship | 2 |
| Remote but limited to countries the user can't work from | 3 |
| Remote and silent on where people can live | 6, note "check location" |
| On-site in a city they won't move to | 3 |
| Level clearly below or far above the target | 4 |
| Pay stated and entirely below the floor | 4 |
| Pay range straddles the floor (floor inside the range) | 7, note "negotiate to the top half" |
| Industry or company type on their avoid list | 3 |
| Recruiter or aggregator post with the real employer hidden | 6 |
| Posted more than 45 days ago | 6, note "may be filled" |

Scoring guide: **9 to 10** apply today, near-perfect; **7 to 8** strong, worth tailoring; **5 to 6** stretch, apply only if pace allows; **0 to 4** skip. Expect most to land 3 to 6. Only a few a week should be 8+.

For each job write: `score`, `reason` (one sentence), and `angle` (the single proof point from the profile to lead with for THIS job, 15 words max).

## Step 4: Save and report
Save `job-matches-<date>.csv` with the columns: score, company, title, location, salary, posted, url, reason, angle, status (blank). Sort by score. Tell the user how to open it: Google Sheets, then File, then Import, then upload.

In chat, show the top 10 (score, company, role, one-line reason, link), how many were skipped and the most common reason. Then suggest: `resume-tailor` for the top 3, and `job-application-tracker` to track them.

## Rules
- Never invent postings, salaries or details. If something isn't in the posting, say "not stated".
- Keep the source and link on every row, and apply on the original page.
- Personal job hunting only: run searches a few times a day at most (Remotive asks for no more than 4 a day) and never republish the listings anywhere. The boards' terms forbid it.
- Read the full posting before scoring a top job: the summary column is only the start of it.
- Quality over volume: 5 tailored applications beat 50 generic ones.
