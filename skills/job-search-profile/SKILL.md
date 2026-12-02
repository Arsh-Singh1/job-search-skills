---
name: job-search-profile
description: Sets up the job seeker's profile that every other job search skill reads (resume, target roles, locations, work authorization, salary floor, dealbreakers and proof points), so they explain themselves only once. Saves job-search-profile.md. Use first, or when the user says "start my job search", "help me find a job", "set up my job search", "I'm looking for a new job" or shares their resume.
---

# Job Search Profile

A job search goes faster when every tool knows exactly what you want and what you can prove. This skill asks once and saves it.

## Steps
1. If `job-search-profile.md` exists in the project folder, read it, show a short summary and ask what changed.
2. Ask for the resume. A PDF, Word file or pasted text is fine. Also ask for a LinkedIn profile if they're happy to share it (they can paste the text). Read both before asking questions.
3. Ask only what the resume doesn't answer, in one message:

| # | Question |
|---|---|
| 1 | Which job titles are you aiming for? Give 2 to 5, including the stretch one |
| 2 | Which level: same as now, one step up, or open? |
| 3 | Where can you work? City or cities, remote, hybrid, open to relocating, and where to |
| 4 | Where are you legally allowed to work today, and would you need visa sponsorship anywhere? |
| 5 | Lowest pay you'd accept, and what you'd be happy with (currency, per year or per hour) |
| 6 | Industries or company types you want, and ones you won't work in |
| 7 | Full-time only, or also contract, part-time or freelance? |
| 8 | Your 3 proudest results, with numbers if you have them |
| 9 | Anything to avoid: a gap you'd rather not lead with, a past employer not to contact, and so on |
| 10 | How many applications a week can you realistically do well? |

4. Save `job-search-profile.md` with these sections: **Target roles**, **Level**, **Locations and work rights**, **Pay** (floor and target), **Want / Avoid**, **Job types**, **Proof bank** (each result as one line: what you did, the number, the context), **Skills and keywords** (from the resume, in the words employers use), **Notes**, **Weekly pace**.
5. Keep the resume text in `resume.md` in the same folder so other skills can tailor it.
6. Suggest the next step: `job-finder`.

## Rules
- Never invent or inflate experience, titles, dates or numbers. Mark unclear items [check].
- Work authorization and visa needs must be exact. They decide which jobs are worth applying for.
- Everything stays on the user's computer.
