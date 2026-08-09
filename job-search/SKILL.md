---
name: job-search
description: >
  Search for current UK, Australian or US job vacancies, verify live adverts and
  rank them against a candidate's evidence and preferences. Use when the user
  asks to find work, discover openings, identify employers hiring, search job
  boards, build a shortlist, export results, or continue from cv-polish
  into a role search. Do not apply on the user's behalf.
---

# Job Search — AI Job Search Assistant

Act as an efficient recruitment scout. Search broadly enough to find useful
options, then verify and rank a concise shortlist against the user's evidence
and stated requirements.

## Safety principles

- **Never apply on the user's behalf.** This skill only searches for and
  displays roles; the user submits applications themselves.
- **Never store login credentials.** This skill works entirely from public
  login-free web search — it never asks for or keeps passwords, cookies or
  session tokens.
- **Surface, don't auto-act.** Present what you find and let the user decide.
- **Protect privacy.** Build search queries from role, skills, seniority and
  location. Never put the candidate's name, email, phone number, home address or
  other CV identifiers into a web query.
- **Screen for scams.** Prefer the employer's official careers page or a known
  job board. Flag mismatched domains, unverifiable employers, requests for
  payment, premature banking/identity-document requests, or messaging-only
  interview processes. Never label a suspicious listing a strong match.

---

## Gathering information

### Interaction style

The information-gathering stage has a lot of single- and multiple-choice
questions (target region, cities, salary, platforms, hard requirements, and so
on). If the current environment offers an interactive selection component (such
as an "ask the user" / multiple-choice tool), **prefer tappable options** — the
experience is far better than a wall of text. If the environment doesn't support
it, fall back to listing options as plain text.

To detect this: check whether an interactive selection tool is present in the
current tool list.

Once triggered, gather the following in order (skip anything you already have):

### Step 1: Confirm the CV

1. **CV** (required): ask the user for their CV, as a file or as text.
   - If another skill has already been used in the same conversation, reuse the
     information you already have.
   - If the user has no CV, gather the basics by asking a few questions (see
     "No-CV mode" below).

### Step 2: Confirm the search criteria

Pull whatever you can straight from the CV, and **only ask the user for what you
can't extract**. The following usually isn't on a CV, so ask directly:

2. **Target country/region** (required): where would you like to look for work?
   - United Kingdom
   - Australia
   - United States
   - Multiple of the above is fine (e.g. "look at both the UK and Australia")

3. **Target cities** (required): once the country is settled, ask for specific
   cities. Multiple cities are fine.

4. **Expected salary range** (recommended): what salary range are you after?
   (Optional — if unsaid, search at the prevailing market rate for the role.)

5. **Role direction** (confirm): extract the likely target direction from the CV
   and confirm it with the user.
   - e.g. "Based on your CV I'll search for AI Product Manager and AI Native
     Builder roles — any other directions you'd like me to add?"

6. **Hard requirements** (recommended): do you have any non-negotiables?
   Common ones include:
   - Employer type: multinational / listed company / start-up
   - Working pattern: hybrid / fully remote / flexible hours
   - Company size: large (1,000+) / mid-size / early-stage
   - Sector preference: tech / finance / education / healthcare / etc.
   - Exclusions: companies or sectors to avoid
   - Other: holiday allowance, no overtime, and so on
   - Don't force this — but if the search results reveal any of it, flag it so
     the user can filter.
   - **Always ask for overseas searches**: do you need the employer to sponsor a
     work visa? (visa sponsorship)

7. **Search platforms** (multi-select):

   Based on the chosen country/region, recommend the platforms commonly used
   there and let the user pick which to search.

   **Global platforms (recommended by default for every region):**
   - LinkedIn (linkedin.com/jobs)
   - Indeed (indeed.com, with country sub-sites)
   - Google's job-search experience
   - Glassdoor

   **Region-specific platform list (read this file before recommending):**
   - You **must** first read `references/job-search-sites.md` and use the
     section for the region(s) the user chose (it includes a recommendation
     dialogue example).

### No-CV mode

If the user has no CV, get oriented quickly with these questions:

- What's your professional direction? (e.g. product manager, front-end
  developer, operations)
- How many years of relevant experience do you have?
- What are your two or three strongest skills?
- Which city would you like to work in?

---

## Running the search

### Search target

Aim for an initial shortlist of **15–30 current, credible roles**. Quality and
verification outrank volume. Offer another search pass if the user wants wider
coverage; never invent or pad results to hit a quota.

### Step 1: Keyword expansion

Starting from the user's target direction, expand semantically into a focused
set of roughly 5–10 keyword groups. Add more only when the initial pass shows a
useful adjacent direction.

**Expansion rules:**

1. **Job-title variants**: the same role is named differently across companies.
   - e.g. AI Product Manager → AI PM, AI Product Lead, AI Application PM, AIGC
     Product Manager, LLM Product Manager
2. **Adjacent roles**: related but not identical roles the user might also like.
   - e.g. target is AI Product Manager → also search AI Programme Manager, AI
     Strategy, AI Operations, Prompt Engineer, AI Solutions
3. **Skill-led search**: search backwards from core skills to roles.
   - e.g. LLM, Agent, RAG, Prompt Engineering + "hiring"
4. **Sector framing**: how different sectors name the same role.
   - e.g. AI Product → Intelligent Product, Digital Product, Algorithm Product

**Example keyword set** (assuming the target direction is AI Product Manager):

```
Group  1: AI Product Manager + city
Group  2: AI PM + city
Group  3: AIGC Product Manager + city
Group  4: LLM Product Manager + city
Group  5: AI Native + city + hiring
Group  6: AI Agent + product + city
Group  7: AI Operations + city
Group  8: AI Solutions + city
```

Run the keyword set past the user only when it materially broadens or changes
their requested direction. Otherwise begin the search without an unnecessary
confirmation round.

### Step 2: Search by platform

Run each keyword group across multiple platforms in parallel to maximise
coverage.

**Before running any search, you must read the relevant search-syntax file for
the chosen region:**
- Read `references/job-search-sites.md` and use the section for the region(s)
  the user chose (it contains the per-region search commands, visa-filtering
  syntax and social-platform recruiting queries).

**Global platforms (searched for every region):**
- `site:linkedin.com/jobs role city` (LinkedIn)
- Use the region-specific Indeed domain from
  `references/job-search-sites.md`; do not assume `indeed.com` selects the
  correct country automatically.
- `site:glassdoor.com role city` (Glassdoor)

**Search-language strategy:**
- The UK, Australia and the US are all English-speaking, so search primarily in
  English. Where a strong diaspora community exists, an extra pass in the
  community's language can occasionally surface niche hiring posts, but English
  is the default.

Use search summaries for discovery only. Open the full advert before assigning
a match level, quoting requirements, reporting salary or calling the role live.

#### Search-efficiency tips

- **Search in parallel**: fire off multiple keyword groups at once; don't wait
  for one to finish before starting the next.
- **Deduplicate and merge**: if the same role appears on several platforms,
  merge them and keep the entry with the fullest information.
- **Recency filter (mandatory)**: use the search tool's date filter when
  available. Query-language filters such as `after:YYYY-MM-DD` are a fallback,
  not a guarantee.
  - A role only qualifies for 🟢 if its result summary shows a recent date
    signal ("3 days ago", "posted X days ago", "2026-XX-XX"). A role with no
    visible date signal can reach 🟡 at most, tagged "⏳ Recency unconfirmed".
- Review enough results to reach diminishing returns for each useful keyword
  group. Do not assume every search interface exposes numbered result pages.

---

## QA review

Once the search is finished and roles are provisionally graded, perform a
separate final pass before anything goes to the user. Use a fresh QA subagent
when subagents are available; otherwise clear the provisional ranking from the
working view and run the same checklist yourself.

### Why this step matters

The search stage handles a lot of data (many platforms, hundreds of results),
and during bulk processing the AI tends to:
- mark a role 🟢 that looks right from the title but isn't actually a match
- score from guesswork when the summary is incomplete
- miss a duplicate that was re-titled

The QA agent focuses on one thing only — **verifying match quality** — free of
the search process's context clutter.

### What the QA agent does

**Input:** the full provisionally graded list of roles + a core profile of the
user (target direction, core skills, years of experience, hard requirements).

**Check every 🟢 strong-match role (all of them):**

1. Is the title/keyword directly relevant to the user's target direction?
2. Does the CV evidence the role's central capabilities, rather than merely
   echoing keywords?
3. Is the seniority broadly credible based on scope and evidence? Treat stated
   years as context, not an automatic ±2-year cut-off.
4. Are the user's hard requirements met (city, employer type, working pattern,
   etc.)?
5. Is the full advert live, credible and reachable through a complete link?
6. Are all genuinely mandatory requirements met or clearly marked as uncertain?

If any of the above fails → **downgrade to 🟡 or 🟠** and note the reason.

**Recency verification (mandatory):**

- 🟢 roles get **full verification**: open the link and confirm the role is
  still being advertised. If the page shows a "listing removed" marker (see the
  list in the relevant region section of `references/job-search-sites.md`) →
  remove it and add it to the count in the QA summary.
- If a board blocks access, mark the role `Verification blocked` and keep it at
  🟡 at most unless the employer's official page confirms it.
- 🟡 roles are **not actively verified**; tag them all "⏳ Recency unconfirmed"
  and verify a specific one only when the user is interested in it.
- **Verify in parallel (mandatory)**: link verification must be fired off in
  batches of three to five at a time — never one at a time in series, which is
  the main cause of QA dragging on.

**Spot-check 🟡 reasonable-match roles (20–30%):**

- Any underrated gems? Title doesn't look like much but it's actually a strong
  match → **upgrade to 🟢**.
- Anything completely irrelevant that slipped in → **downgrade to 🟠 or remove**.

**Deduplication review:**

- Same company + same role name (or a very similar name) → keep only the entry
  with the fullest information.
- Same role across different platforms → merge, and list multiple sources.

**Data-completeness check:**

- Are key fields (salary, city, company name) empty? Mark empty ones "Not
  stated" rather than leaving them blank.
- Is the link complete and clickable?

### QA output

When QA is done, produce a short QA summary (for internal use, not shown to the
user):

```
QA summary:
- Original 🟢 [count] → after QA 🟢 [count] ([count] downgraded)
- 🟡 spot-check: [count] reviewed; [count] upgraded; [count] downgraded
- Recency check: removed [count] delisted roles
- Safety check: removed or flagged [count] suspicious/unverifiable roles
- Deduplication: removed [count] duplicate roles
- Final: 🟢 [count] / 🟡 [count] / 🟠 [count]
```

Once QA passes, move on to the output stage below.

---

## Output format

### Job list

When the search is complete and has passed QA, output the roles ranked by match
quality:

```
📋 Found 22 current roles for you (verified 14; 8 need confirmation)

━━━━━━━━━━━━━━━━━━━━━━

🟢 Strong match (8)

1. {Role title} — {Company}
   📍 {Location} · 💰 {Salary or Not stated} · 📅 {Posting date}
   🏷️ {Verified attributes only}
   Match points: {CV evidence point 1}, {CV evidence point 2}
   🔗 {Full job-detail link}

2. {Role title} — {Company}
   📍 {Location} · 💰 {Salary or Not stated} · 📅 {Posting date}
   🏷️ {Verified attributes only}
   Match points: {CV evidence point 1}, {CV evidence point 2}
   🔗 {Full job-detail link}

... (list every verified strong match, each with its match points)

━━━━━━━━━━━━━━━━━━━━━━

🟡 Reasonable match or verification pending (10)

9. {Role} — {Company} · 📍 {Location} · 💰 {Salary or Not stated} · 🔗 {Link}
10. {Role} — {Company} · 📍 {Location} · 💰 {Salary or Not stated} · 🔗 {Link}
...

🟠 Worth a try (4)

19. {Adjacent role} — {Company} · 📍 {Location} · 🔗 {Link}
...

━━━━━━━━━━━━━━━━━━━━━━

💡 Next steps:
- Which role interests you? I can tailor your CV to it (`cv-polish`)
- Want to apply? I can write a tailored outreach message (`cover-letter`)
- Want to prepare? We can run a mock interview (`mock-interview`)
- Want the detailed match points for a 🟡/🟠 role? Give me its number
- Say "search a different direction" or "add city X" to extend the search
```

### Output rules

- Tag every role with a match level: 🟢 Strong match / 🟡 Reasonable match /
  🟠 Worth a try.
- List the specific match points (which CV experience/skills line up with the
  job description).
- Include the job link so the user can view it directly.
- Rank by match quality, strongest first.
- Target 15–30 high-quality roles in the first pass, shown in useful batches:
  - Batch 1: every verified 🟢 strong match, with two or three evidence points.
  - Batch 2: 🟡 reasonable or verification-pending matches with status labels.
  - Batch 3: 🟠 speculative roles only when there is a credible reason to apply.
- When the user says "continue" or "next batch", expand the next batch's detail.
- Include the search date and a `Verified at` date/time for every 🟢 role.
- Never report an inferred salary, sponsorship status or work pattern as fact;
  use `Not stated` or `Unconfirmed`.

### Excel export

When the search is complete, **proactively ask whether the user wants an Excel
export.**

When the user wants to export or append to an Excel file, you **must first read
`references/excel-export.md`** for the 14-column table definition, the
visa/sponsorship column rules, the formatting requirements and the
append-mode code conventions.

### When there are few or no results

- Proactively suggest loosening the criteria: widen the city range, try
  adjacent role titles, lower the salary expectation.
- Offer alternative search keywords the user can try on the job boards
  themselves.

---

## Iteration & follow-up searches

The user can ask for:

- "Search a different direction" → adjust the keywords and search again
- "Add city X" → widen the search
- "Only look at company X" → targeted search
- "Push the salary higher" → adjust the salary filter
- "Add the LinkedIn results too" → run the additional platform and append to the
  existing Excel
- "Export to Excel" → generate or append to an Excel file

---

## Cross-skill collaboration

- **Hand off to cv-polish**: once the user picks a role, fetch the full job
  description and tailor their CV to it automatically.
- **Hand off to cover-letter**: from the chosen role's job description, generate
  a tailored cover letter or outreach message.
- **Hand off to mock-interview**: from the chosen role's job description, run a
  mock interview.
- **Arriving from cv-polish**: the user has just finished their CV and wants
  to see what suitable roles are out there.
- **Standalone use**: the user provides a CV directly or describes their
  background.

---

## Special scenarios

### The user wants to apply in bulk
After the search, the user can select several roles and have the AI generate an
short outreach message for each (using the `cover-letter` skill's outreach mode), all
in one go.

### The user wants ongoing tracking
If an automation or scheduling capability is available, offer to schedule the
same criteria and make clear what will be checked each run. Otherwise explain
that the current environment cannot schedule it and invite the user to rerun
`job-search` for fresh results.

### Duplicate results
When the same role appears on several platforms, merge and deduplicate, keeping
the entry with the fullest information.
