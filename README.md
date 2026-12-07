# Job Search Skills for Claude Code, Codex and AI agents

**9 free AI job search skills that turn your AI agent into a career coach and job-hunting assistant.** Find real jobs from free sources and score them against what you want, tailor your resume for each one, write cover letters, track applications in Google Sheets, prepare for interviews, fix your LinkedIn, get referrals and negotiate your salary.

Built by [ApsteQ](https://apsteq.com) from the job-search system we built and use ourselves. Made by [Arsh Singh](https://github.com/Arsh-Singh1).

![License: MIT](https://img.shields.io/badge/license-MIT-blue) ![Skills: 9](https://img.shields.io/badge/skills-9-green) ![No API keys](https://img.shields.io/badge/API%20keys-none-brightgreen) ![By ApsteQ](https://img.shields.io/badge/by-ApsteQ-black)

- **No accounts, no API keys, no paid tools.** Jobs come from free public sources. Your tracker lives in Google Sheets.
- **Works with** Claude Code, OpenAI Codex, Cursor, Gemini CLI and any agent that reads `SKILL.md` files.
- **Made for job seekers, not engineers.** Share your resume and talk in plain English.

---

## Install

**Any agent (recommended):**
```bash
npx skills add Arsh-Singh1/job-search-skills
```

**Claude Code plugin:**
```
/plugin marketplace add Arsh-Singh1/job-search-skills
/plugin install job-search-skills@job-search-skills
```

**By hand:** copy the folders inside `skills/` into your agent's skills folder (for Claude Code: `~/.claude/skills/`).

The only requirement is Python 3 for the job finder (already on Mac and most Linux; on Windows install it from python.org, where the command is `python` or `py`). No packages to install.

## Start here

Open your agent in a new folder for your job search, put your resume in it, and say:

> Start my job search. My resume is in this folder.

That runs `job-search-profile`, which reads your resume, asks a few questions (target roles, locations, work rights, pay) and saves `job-search-profile.md`. Every other skill reads it.

Then:

> Find me jobs and tell me which 5 to apply to first

---

## The skills

| Skill | What it does | Say something like |
|---|---|---|
| [job-search-profile](skills/job-search-profile) | Learns your resume, targets, work rights and pay floor once | "Start my job search" |
| [job-finder](skills/job-finder) | Finds current jobs on free boards and company career pages, scores each 0 to 10 for you, saves a ranked sheet | "Find me jobs" |
| [resume-tailor](skills/resume-tailor) | Tailors your resume to one job, ATS-friendly, with a keyword match table, never invented | "Tailor my resume for this job" |
| [cover-letter](skills/cover-letter) | Short, specific cover letters and "why us" answers | "Write a cover letter for this" |
| [job-application-tracker](skills/job-application-tracker) | Tracker for Google Sheets, follow-up reminders and a weekly review | "I applied to Acme today" |
| [interview-prep](skills/interview-prep) | Company research, your pitch, a 90-day plan, likely questions and mock interviews | "Prep me for my interview" |
| [linkedin-profile](skills/linkedin-profile) | Headline, About, experience and Open to Work set up so recruiters find you | "Fix my LinkedIn" |
| [networking-outreach](skills/networking-outreach) | Who to contact, plus referral requests and messages that get replies | "Help me get a referral at Acme" |
| [salary-negotiation](skills/salary-negotiation) | Researched pay range, scripts for expectations and countering an offer | "I got an offer, help me negotiate" |

## Use one skill by name

You don't have to remember names: ask in plain English and your agent picks the right skill. To call one directly:

| Where | How |
|---|---|
| Claude Code (installed with `npx skills` or by hand) | Type `/resume-tailor`, or say "Use the resume-tailor skill" |
| Claude Code (installed as a plugin) | Type `/job-search-skills:resume-tailor` |
| Codex, Cursor, Gemini CLI and others | Say "Use the resume-tailor skill" |

Example: *"Use the resume-tailor skill. Tailor my resume for this job: <paste the link>"*

**Want only one skill?** Install just that one:
```bash
npx skills add Arsh-Singh1/job-search-skills --skill resume-tailor
```
Add `-g` to install it for every project on your computer, or `--list` to see all 9 skills first.

## Where the jobs come from

| Source | What it covers |
|---|---|
| [Remotive](https://remotive.com), [Remote OK](https://remoteok.com), [Himalayas](https://himalayas.app), [We Work Remotely](https://weworkremotely.com) | Remote jobs worldwide |
| [Arbeitnow](https://www.arbeitnow.com) | Jobs in Europe, many in Germany |
| [Hacker News "Who is hiring?"](https://news.ycombinator.com) | Monthly thread, mostly tech startups |
| Company career pages on Greenhouse, Lever and Ashby | Any company you name that uses them (most startups and scale-ups) |

All of these publish free public feeds. Every result keeps its source and link, so you always apply on the original page. Use them for your own job hunt only: run searches a few times a day at most (Remotive asks for no more than 4 a day) and don't republish the listings, which their terms forbid. The boards are strongest for remote roles and the US and Europe; for local jobs elsewhere, add your target companies and paste links from local job sites.

LinkedIn, Indeed and Glassdoor don't allow automated searching, so the skills don't scrape them. Set alerts there and paste in the links you like; the job finder scores them the same way.

The helper is one file, [`scripts/jobs.py`](scripts/jobs.py), Python standard library only. Read it before you run it.

## FAQ

**Will it apply for me?** No. It finds, scores, tailors and writes. You click apply. That keeps your applications accurate and your accounts safe.

**Will it make things up on my resume?** No. Every skill is told never to invent jobs, titles, numbers or skills, and to mark anything unclear for you to check.

**Is my data shared?** Your resume and profile stay in your folder on your computer. The skills run inside your own agent.

**Does it work outside the US?** Yes. Tell it your country, work rights and currency. The free boards are strongest for remote and tech jobs. For local jobs, paste links from local job sites and it scores them the same way.

## More from ApsteQ

- [app-marketing-skills](https://github.com/Arsh-Singh1/app-marketing-skills): ASO audits, App Store keywords, screenshots and launch plans for app founders.
- [content-marketing-skills](https://github.com/Arsh-Singh1/content-marketing-skills): viral hooks, reel scripts, an AI reel generator, YouTube transcripts and more.
- [lead-generation-skills](https://github.com/Arsh-Singh1/lead-generation-skills): find B2B leads from free data, cold email that gets replies, deliverability.
- [local-business-marketing-skills](https://github.com/Arsh-Singh1/local-business-marketing-skills): Google Business Profile, Google reviews, local SEO and a mobile landing page test for local businesses.
- ⭐ Star this repo to hear about new packs.

## Contributing

Know a free job source with a public feed, or found a broken one? Open an issue or a pull request. Keep skills free of paid tools and API keys.

## Disclaimer

Not affiliated with or endorsed by any job board, LinkedIn, Indeed, Glassdoor, Greenhouse, Lever or Ashby. All trademarks belong to their owners. Career guidance only, not legal, immigration or tax advice.

## License

MIT. Use it, change it, share it with someone who's job hunting.
