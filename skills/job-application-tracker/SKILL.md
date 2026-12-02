---
name: job-application-tracker
description: Keeps a job application tracker in Google Sheets or Excel (company, role, link, date applied, status, contact, next follow-up date), updates it as the user applies and hears back, writes follow-up emails at the right time, and gives a weekly review of what's working. Use when the user says "job application tracker", "track my applications", "job tracker spreadsheet", "follow up on application", "I applied to", "I got an interview" or "I got rejected".
---

# Job Application Tracker

A job search is a pipeline. Tracking it shows which kind of application gets replies and stops follow-ups slipping.

## The tracker
Create or update `job-tracker.csv` in the project folder with these columns:
`company,role,url,source,score,applied_on,status,contact_name,contact_email_or_link,next_action,next_action_on,salary,notes`

`status` values, in order: `to apply` → `applied` → `screen` → `interview` → `final` → `offer` → `accepted`, or `rejected`, `withdrawn`, `no reply`.

To use it in Google Sheets: File, then Import, then upload `job-tracker.csv`, then "Replace spreadsheet". Freeze row 1 and add a filter. To push updates later, re-import the CSV, or ask the agent to give you the rows to paste.

## Updating
When the user says what happened ("applied to Acme today", "got a screen with Beta on Friday", "rejected by Gamma"):
1. Update the row (or add it; pull company, role and link from `job-matches-*.csv` if it's there).
2. Set `next_action` and `next_action_on`:
   - Applied: follow up 7 business days later if no reply.
   - After a screen or interview: a thank-you the same day, then follow up 5 business days later.
   - No reply after 2 follow-ups: mark `no reply` and move on.
3. Show the 5 most urgent next actions.

## Follow-up messages
Write them when they're due. Keep them short (under 80 words), add one new piece of value (a relevant result, a short idea for their problem), and make a clear, easy ask. Never guilt-trip. Thank-you notes after interviews name one specific thing discussed.

## Weekly review (suggest every Friday)
From the tracker, report:
- Applications sent this week vs the target pace in `job-search-profile.md`.
- Reply rate overall and by source (boards, company pages, referrals). Referrals usually win by a wide margin.
- Reply rate by score band: if 5 to 6 scores never reply, stop applying to them.
- Stuck items, follow-ups due, and interviews coming up (suggest `interview-prep`).
- One change for next week.

## Rules
- The tracker is the source of truth. Read it before saying anything about status.
- Never send emails yourself unless the user explicitly asks and your agent has a mail tool. Drafts are the default.
