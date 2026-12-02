---
name: networking-outreach
description: Finds the right people to contact at a target company (hiring manager, team members, alumni, recruiters) and writes short referral requests, LinkedIn connection notes and cold emails that get replies, with a polite follow-up plan. Use when the user says "referral", "ask for a referral", "networking", "message a recruiter", "cold email a hiring manager", "LinkedIn connection message" or "reach out to someone at".
---

# Networking Outreach

Referred candidates are far more likely to get interviews than cold applicants. A short, specific message to the right person often beats 20 applications.

## Before you start
Read `job-search-profile.md`. Get the target company and role (from `job-matches-*.csv` or the user).

## Step 1: Who to contact (in this order)
1. **The hiring manager**: usually the person the role reports to. The posting often says ("reports to the VP of Growth").
2. **Someone on the team**, at the same level or one above.
3. **Shared connections**: alumni from the same school or past employer, mutual connections, people from the same community.
4. **The recruiter** for that function.
How to find them, by hand: search LinkedIn for "<company> <team or title>", and check the company's team page, blog authors and conference speakers. The agent can't search LinkedIn for the user; it gives them the exact searches to run and they paste back names and titles.

## Step 2: Messages
Keep every message under 80 words (LinkedIn connection notes have a short limit, so aim for 200 characters there), and make it about them first.

**Connection note**: one shared thing + why them + a soft ask.
`Hi Sam, fellow ex-Beta Analytics here. I'm applying for the Data Analyst role on your team and would love 10 minutes to hear how the team works. No pressure if you're busy.`

**Referral request** (to someone they know a little): the role link, why they fit in one line, and an easy yes ("happy to send a short blurb you can forward").

**Hiring manager email**: one line on their problem (from the posting or news), one line of proof, and an ask for a short call. Attach nothing in the first email.

**Recruiter note**: role, fit in one line, work rights and availability. Recruiters want the facts.

Give 2 versions of each so the user can pick the one that sounds like them.

## Step 3: Follow-up
One polite follow-up after 5 to 7 days, adding something new. Then stop. Log every contact in `job-tracker.csv` (`contact_name`, `next_action`) via `job-application-tracker`.

## Rules
- Never mass-message, automate connection requests or scrape LinkedIn. It breaks LinkedIn's terms and gets accounts restricted.
- Never pretend to know someone or invent a shared connection.
- Finding emails: use what's public (the company site, the person's own pages). Don't guess personal emails.
