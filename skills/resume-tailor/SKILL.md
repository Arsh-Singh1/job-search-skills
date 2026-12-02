---
name: resume-tailor
description: Tailors the user's resume to one specific job posting so it passes ATS keyword filters and makes a recruiter shortlist it in seconds, without inventing anything. Rewrites the summary and bullets around the job's top requirements, shows a keyword match table, and exports an ATS-friendly resume via Google Docs or PDF. Use when the user says "tailor my resume", "resume for this job", "ATS resume", "optimize my resume", "resume keywords", "improve my CV" or shares a job link with their resume.
---

# Resume Tailor

A recruiter spends seconds on a first look, and many companies filter resumes by keywords first. One resume tailored to the job beats ten generic ones.

## Before you start
Read `job-search-profile.md` and `resume.md` if they exist. Otherwise ask for the resume. Get the job posting: the link (open it) or the pasted text.

## Step 1: Decode the job
List:
- **Top 5 requirements**, in the order the posting stresses them. Repeated words and the first bullets matter most.
- **Keywords**: exact phrases for skills, tools, certifications and the job title itself.
- **The real problem** this hire solves ("they need someone to rebuild the onboarding funnel"). Read between the lines.

## Step 2: Match table
| Requirement / keyword | Where the resume proves it | Gap? |
|---|---|---|
Mark true gaps honestly. A gap the user really has stays a gap: don't fake it, and suggest how to address it in the cover letter or interview instead.

## Step 3: Rewrite
- **Title line**: match the job title where it's honest ("Senior Data Analyst", not "Data Wizard").
- **Summary**: 2 to 3 lines. Who they are, the result most relevant to this job, and what they'll do for this employer.
- **Bullets**: lead with the result, then how. Use "Grew X by Y% in Z months by doing W". Put the most relevant bullets first in each role. Use the posting's exact keywords where they're true.
- **Skills section**: the matched keywords, in the posting's wording.
- **Cut** whatever doesn't help this job. Keep it to 1 page for under 10 years' experience, 2 pages at most otherwise.

## ATS-safe format
Single column, standard headings (Summary, Experience, Skills, Education), no tables, text boxes, icons or photos, dates as "Jan 2023 to Present", and a normal font. Save as `.docx` or PDF with real text (not an image).

## Output
1. The match table, with a score out of 100: the share of the top requirements clearly proven.
2. The tailored resume in clean Markdown, saved as `resume-<company>-<role>.md`.
3. A "what changed" list of 5 to 8 bullets.
4. How to export: paste into a new Google Doc (Docs keeps headings), check it fits the page count, then File, then Download, then PDF or Word. Name it `Firstname-Lastname-Resume-<Company>.pdf`.

## Never
- Invent jobs, titles, dates, degrees, numbers or skills. Every number must come from the user. Mark anything you inferred as [check].
- Add hidden keywords, white text or keyword stuffing. Recruiters spot it and it gets resumes rejected.
- Copy sentences from the job posting word for word into bullets.
