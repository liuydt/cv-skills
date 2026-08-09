# Job boards & search syntax — UK / Australia / US

Last reviewed: 9 August 2026. Platform availability changes frequently; verify
the current domain, regional coverage and access requirements on every search.

## Contents

- Platform catalogue by region
- Login-free discovery queries
- Expired-listing signals

> When recommending platforms to the user, and before running any search, read
> the section for the **region(s) the user has chosen** — you don't need to read
> the whole file.

## Platform catalogue (by region — offer these to the user as a multi-select)

**Broad discovery sources:**
- LinkedIn (linkedin.com/jobs)
- Indeed (indeed.com, with country sub-sites)
- Google's job-search experience (an aggregator within Google Search, not a
  standalone job board)
- Glassdoor

**United Kingdom:**
- Reed (reed.co.uk)
- Totaljobs (totaljobs.com)
- CV-Library (cv-library.co.uk)
- Indeed UK (uk.indeed.com)

**Australia:**
- Seek Australia (seek.com.au) — Australia's largest job board
- Jora (jora.com)
- Indeed Australia (au.indeed.com)
- Relevant Facebook groups — optional and higher-risk; Facebook Local Jobs is
  not an Australian job board

**United States:**
- ZipRecruiter (ziprecruiter.com)
- Monster (monster.com)
- Dice (dice.com) — tech roles
- USAJobs (usajobs.gov) — US government roles
- Wellfound (wellfound.com) — start-ups; formerly AngelList Talent
- Facebook Local Jobs — optional for US local entry-level, service and trade
  roles; do not treat it as a global professional-job board

**Example dialogue:**
> AI: "You're job hunting in Australia — these are the platforms most commonly
> used there. Which would you like to search? (Pick as many as you like, or say
> 'search everything'.)"
> 1. Seek Australia (the largest)
> 2. LinkedIn
> 3. Indeed Australia
> 4. Jora
> 5. Glassdoor
> 6. Relevant Facebook groups (optional; verify carefully)
>
> User: "1, 2, 3"

## Login-free search commands (web search, by region)

**Global (run for every region):**
- `site:linkedin.com/jobs role city` (LinkedIn)
- Use the regional Indeed query below rather than assuming `indeed.com` selects
  the correct country automatically.
- `site:glassdoor.com role city` (Glassdoor)

**United Kingdom:**
- `site:uk.indeed.com role city` (Indeed UK)
- `site:reed.co.uk role city` (Reed)
- `site:totaljobs.com role city` (Totaljobs)
- `site:cv-library.co.uk role city` (CV-Library)
- To filter for visa support, append:
  `"visa sponsorship" OR "skilled worker visa" OR "sponsorship licence"`

**Australia:**
- `site:seek.com.au role city` (Seek Australia)
- `site:jora.com role city` (Jora)
- `site:au.indeed.com role city` (Indeed Australia)
- To filter for visa support, append:
  `"visa sponsorship" OR "sponsor" OR "482 visa"`

**United States:**
- `site:indeed.com role city` (Indeed US)
- `site:ziprecruiter.com role city` (ZipRecruiter)
- `site:monster.com role city` (Monster)
- `site:dice.com role` (Dice — tech roles)
- `site:usajobs.gov role` (USAJobs — US government roles)
- `site:wellfound.com role` (AngelList/Wellfound — start-ups)
- To filter for visa support, append:
  `"h1b" OR "visa sponsorship" OR "work authorization"`

**Social-platform recruiting (optional, discovery only):**
- `site:facebook.com role hiring city` (groups or US Local Jobs; verify the
  employer and official vacancy independently)
- `site:reddit.com role hiring city` (community posts; never treat as verified
  until confirmed on an employer or reputable-board page)

## "Listing removed" markers (for the recency check during QA)

After opening a job link, the following on-page text means the role has been
taken down or has expired, so it should be removed:

- LinkedIn: "No longer accepting applications"
- Indeed: "This job has expired" / "This job is no longer available"
- Seek (AU): "This job is no longer advertised"
- Glassdoor: "This job is no longer available"
- ZipRecruiter / Monster etc.: "This job is unavailable" / "Job closed"
- Generic signals: the page 404s, auto-redirects back to the search page, or the
  job-detail body is empty

Note: this wording can change when a platform redesigns its site. The real test
is whether the page still shows the full job description and a route to apply —
not literal string matching.

## Credibility and scam checks

- Prefer an official employer careers URL when the same role is syndicated.
- Confirm that the employer identity, email domain and apply destination agree.
- Flag payment requests, equipment-purchase cheques, cryptocurrency transfers,
  premature bank/identity requests and messaging-only interviews.
- Do not treat a social post, search snippet or recruiter repost as proof that a
  vacancy is current.
