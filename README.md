# CV Skills

A suite of four composable **Agent skills** covering the job-hunting journey — finding live vacancies, writing a CV, drafting the application, and rehearsing the interview. Each skill is a self-contained folder that Claude/Codex loads on demand, driven by a `SKILL.md` playbook plus supporting references, templates, and scripts.

All four target the **UK, Australian, and US** job markets, adapt terminology/spelling/date conventions per market, and are bound by a strict, shared **honesty principle**: never invent experience, inflate seniority, fabricate motivation, or claim skills the user doesn't have. Claude/Codex reframes and sharpens what the user actually provides — never more.

---

## Table of contents

- [The four skills](#the-four-skills)
- [How the skills fit together](#how-the-skills-fit-together)
- [Quick start](#quick-start)
- [Example requests](#example-requests)
- [Repository structure](#repository-structure)
- [How a skill works](#how-a-skill-works)
- [Skill reference](#skill-reference)
  - [job-search](#job-search)
  - [cv-polish](#cv-polish)
  - [cover-letter](#cover-letter)
  - [mock-interview](#mock-interview)
- [The PDF pipeline](#the-pdf-pipeline)
- [Shared conventions](#shared-conventions)
- [Requirements](#requirements)

---

## The four skills

| Skill | Purpose | Primary output |
|-------|---------|----------------|
| **job-search** | Search live job boards and rank a verified shortlist | Ranked list + optional Excel export |
| **cv-polish** | Build a CV from scratch or polish an existing one | Typeset HTML + text-based PDF |
| **cover-letter** | Draft a targeted cover letter, application email, or outreach | Plain text or formatted HTML + PDF |
| **mock-interview** | Run an interactive interview and score it | Feedback report (text + optional HTML) |

---

## How the skills fit together

The skills are designed to hand off to one another, reusing anything already gathered in the same conversation so the user is never asked twice. The intended end-to-end flow:

```
┌────────────┐   ┌────────────┐   ┌──────────────┐   ┌────────────────┐
│ job-search │ → │  cv-polish │ → │ cover-letter │ → │ mock-interview │
│ find roles │   │ tailor CV  │   │ write letter │   │  rehearse      │
└────────────┘   └────────────┘   └──────────────┘   └────────────────┘
```

`job-search` finds a role and its job description, `cv-polish` tailors the CV to it, `cover-letter` drafts the application, and `mock-interview` prepares the candidate for it — the JD and CV carry forward at each step. Each skill can also be used standalone.

There is no separate `cv-match` skill in the current codebase. Vacancy matching
and evidence-based ranking belong to `job-search`; detailed CV tailoring belongs
to `cv-polish`.

---

## Quick start

The four folders are instruction-first agent skills; the search, writing and
interview workflows do not require a project build step. Open this repository in
a skill-capable Claude/Codex environment and make the skill directories available
to the agent, then ask for the workflow you need in natural language.

Only the local HTML-to-PDF helper needs a Python environment. A reproducible
setup is:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install "playwright>=1.50"
python -m playwright install chromium
```

Poppler is optional but recommended for automatic PDF metadata and
text-extraction checks (`pdfinfo` and `pdftotext`). Install `openpyxl` only when
you need a standalone Excel export and the host environment does not already
provide spreadsheet support.

---

## Example requests

| Skill | Example request |
|-------|-----------------|
| `job-search` | “Use my CV to find current product-manager roles in London, verify the strongest matches, and export the shortlist to Excel.” |
| `cv-polish` | “Tailor this CV to the attached advert for the UK market and produce the Editorial HTML and A4 PDF.” |
| `cover-letter` | “Write a 300-word US cover letter using this resume and job description without inventing any motivation or experience.” |
| `mock-interview` | “Run a realistic hiring-manager interview for this role, one question at a time, then give me a scored report.” |

---

## Repository structure

```
CV Skills/
├── README.md
├── .gitignore
├── job-search/
│   ├── SKILL.md                      # Search, verify, rank vacancies
│   └── references/
│       ├── job-search-sites.md       # Job boards & search syntax per market
│       └── excel-export.md           # 14-column .xlsx export spec
├── cv-polish/
│   ├── SKILL.md                      # CV creation & optimisation
│   ├── references/
│   │   └── design-system.md          # Full spec for all six templates
│   ├── templates/
│   │   └── cv-template.html          # Editorial reference implementation
│   └── scripts/
│       └── generate_pdf.py           # HTML → text-based PDF (Playwright)
├── cover-letter/
│   └── SKILL.md                      # Letter/email/outreach writer
└── mock-interview/
    ├── SKILL.md                      # Three-stage interview simulator
    └── references/
        ├── interview-questions.md    # Stage rules, probing logic
        └── report-spec.md            # Report structure & HTML spec
```

---

## How a skill works

Every skill is defined by a `SKILL.md` with YAML front-matter:

```yaml
---
name: job-search
description: >-
  Search for current UK, Australian or US job vacancies, verify live adverts and
  rank them against a candidate's evidence and preferences. Use when the user
  asks to find work... Do not apply on the user's behalf.
---
```

- **`name`** — the skill identifier.
- **`description`** — tells Claude/Codex *when* to trigger the skill: trigger phrases, keywords, hand-off cues, and explicit "do not use for…" boundaries that keep neighbouring skills from overlapping.

The body of each `SKILL.md` gives Claude/Codex its persona, honesty/safety rules, an information-gathering flow (preferring interactive multiple-choice when the environment supports it, falling back to plain-text lists otherwise), and step-by-step generation and QA instructions. Larger specs live in `references/*.md` and are read on demand to keep the main file lean; `templates/` hold output scaffolding; `scripts/` hold executable helpers.

---

## Skill reference

### job-search

Searches live vacancies across UK/AU/US boards and returns a verified, ranked shortlist. **It never applies on the user's behalf.**

- **Safety-first:** login-free public web search only; never stores credentials; never puts personal identifiers into queries; screens listings for scams (mismatched domains, payment requests, messaging-only interviews).
- **Discovery:** expands the target role into ~5–10 keyword groups (title variants, adjacent roles, skill-led, sector framing) and searches global + region-specific boards in parallel. Board catalogue and per-region search syntax (including visa-sponsorship filters and "listing removed" markers) live in `references/job-search-sites.md`.
- **Mandatory QA pass:** a dedicated review re-verifies every 🟢 strong match against the CV, confirms the advert is still live (batched link checks), spot-checks 🟡 roles, deduplicates across platforms, and fills missing fields.
- **Output:** 15–30 roles tagged 🟢 Strong / 🟡 Reasonable / 🟠 Worth a try, each with location, salary (or `Not stated`), posting date, CV-evidence match points, and a full link. Inferred salary/sponsorship/work-pattern is never reported as fact.
- **Excel export** (spec in `references/excel-export.md`): a colour-coded 14-column `.xlsx` with a visa/sponsorship column, freeze panes, autofilter, and append-mode support for adding later result batches.
- **Hands off** to `cv-polish` to tailor the CV to a chosen role, and to `cover-letter` / `mock-interview` for the roles the user picks.

### cv-polish

Creates a new CV or improves an existing one, finishing with verified HTML + PDF.

- **Two paths.** *Path A* builds from scratch over ~6 short rounds (basics, personal details, education, experience, skills, confirmation). *Path B* polishes an uploaded CV (PDF/DOCX/text/Markdown) with a chosen optimisation focus — including tailoring to a specific advert handed over from `job-search`.
- **Deep-dive ("Grill") mechanism.** During the experience round, Claude/Codex surfaces stronger material with up to 2–3 targeted follow-ups per role when a description is too thin, weakly matched to the target advert, or under-sold — always confirming new facts before writing them in.
- **Six template styles** (see `references/design-system.md`): `01 Editorial`, `02 Minimal`, `03 Sidebar Navy`, `04 Sidebar Charcoal`, `05 Dark Header`, `06 Elegant` — each with a defined type scale, spacing, colour system, and print rules. The repository includes a complete Editorial reference implementation in `templates/cv-template.html`; the other five are generated from the design-system specification. A custom accent colour can be swapped in via the `--accent` / `--accent-light` CSS variables.
- **Interactive HTML output.** Every generated template must include **Export PDF** (native `window.print()` for real, selectable text), **Edit mode** (in-browser editing), and **Save edited HTML** (persists edits for re-conversion). html2pdf.js is deliberately banned because it rasterises text.
- **Strict output QA** before delivery: confirm page size/count, inspect every page for clipping and stranded headings, extract and compare text, and check reading order (critical for sidebar layouts). Output is never called "ATS-safe" unless text extraction and reading order both pass.
- **Hard rules:** no photos; 1–2 pages for standard commercial CVs (body text never below 11px); market-correct paper size (A4 vs US Letter); factual fields copied verbatim.

### cover-letter

Drafts truthful, role-specific applications in three output modes.

- **Modes:** **plain text** (paste into an email/form), **formatted document** (HTML + PDF matching the CV's look), and **short outreach** (80–180-word hiring-manager message).
- **Structure:** opening → core match (best 1–2 CV experiences tied to the JD) → distinctive value (what a CV can't show) → confident close. Full letters run ~250–400 words.
- **Market conventions** are enforced: UK/AU "Yours sincerely / faithfully" and `DD Month YYYY`; US "Sincerely / Best regards" and `Month DD, YYYY`. Titles, honorifics, and gender are never invented.
- **Guardrails:** no empty filler, no CV restatement, no fabricated enthusiasm for an organisation, no over-humility or over-confidence. Reuses the CV/JD from `cv-polish` or `job-search` when present; has a No-CV mode for gathering essentials directly.

### mock-interview

Runs a realistic, interactive interview and returns a scored feedback report.

- **Three stages** (rules and probing logic in `references/interview-questions.md`): **HR** (5–6 Qs — motivation, alignment), **Hiring manager** (6–8 Qs — project depth, layered probing, scenarios), **Senior leadership** (4–5 Qs — strategic thinking, growth). Also supports single-stage or targeted drills.
- **Realism:** one question at a time, no feedback mid-interview, tone shifts per interviewer, 2–3 layers of follow-up max. User can `skip`, `pause`/`continue`, or `end interview` at any point. Optional company research paraphrases real interview-experience themes into original practice questions.
- **Report** (structure and HTML spec in `references/report-spec.md`): overall score, six competency bars, per-question feedback (strengths / weaknesses / actionable fix / a *personalised* model answer built from the user's own experience), full question set, and a prioritised prep action list.
- **Honesty & fairness:** clearly differentiated 1–10 scores (no clustering at 7–8), specific weakness analysis, no model answers that invent facts, and assessment of role-relevant evidence only — never age, accent, or any protected characteristic. Labels are rehearsal feedback, never "hire / no hire".

---

## The PDF pipeline

`cv-polish` produces a self-contained HTML CV, then converts it to a **text-based** (selectable-text) PDF via [`cv-polish/scripts/generate_pdf.py`](cv-polish/scripts/generate_pdf.py):

```bash
# UK / Australia (A4 is the default)
python cv-polish/scripts/generate_pdf.py "Jane Doe-CV.html"

# Explicit output path + US Letter for a US resume
python cv-polish/scripts/generate_pdf.py "Jane Doe-Resume.html" "Jane Doe-Resume.pdf" --page-size Letter
```

**Arguments:** `html_path` (required), `pdf_output_path` (optional; defaults to the HTML path with a `.pdf` suffix), and `--page-size {A4,Letter}` (default `A4`).

Internally it launches headless Chromium with Playwright, waits for fonts and network idle, emulates print media, and renders a **tagged** PDF with a document outline, zero margins, and backgrounds enabled. Where Poppler is available it then verifies the result: `pdfinfo` reports the page count and page size, and `pdftotext` confirms the PDF contains extractable text (raising an error if it doesn't, warning if the check can't run).

---

## Shared conventions

- **Market awareness.** UK/AU use "CV", British/Australian spelling, and A4; US uses "resume", American spelling, and US Letter. Defaults to UK when the market is unknown; switches automatically once the user picks the US.
- **No photos.** CVs are photo-free to avoid bias and ATS image-handling issues.
- **Verbatim factual fields.** Names, contact details, institutions, dates, job titles, grades, awards, and qualifications are copied exactly — never paraphrased or "improved". Suspected typos are flagged for confirmation, not silently changed.
- **De-duplication before output.** Every generative skill checks for repeated roles, projects, bullets, and skills before producing a document.
- **Privacy & safety.** `job-search` never stores credentials or personal identifiers in queries and actively screens for scams; it surfaces roles but never applies.
- **Self-contained HTML.** Reports and CVs inline all CSS and prefer system font stacks so pagination and appearance don't depend on remote services. User-provided text is HTML-escaped and link schemes are restricted to `https:` / `mailto:`.

---

## Requirements

- A skill-capable Claude/Codex environment with file access to this folder.
- **For the PDF pipeline:** Python 3.10+ (type hints use 3.10+ syntax), [Playwright **≥ 1.50**](https://playwright.dev/python/) with Chromium installed — the version floor matters because `generate_pdf.py` uses the `tagged` / `outline` options of `page.pdf()`, which older Playwright releases reject — and optionally [Poppler](https://poppler.freedesktop.org/) (`pdfinfo`, `pdftotext`) for the automatic page-size and text-extraction checks.
- **For Excel export in `job-search`:** the environment's spreadsheet capability, or `openpyxl`.

```bash
python -m pip install "playwright>=1.50"
python -m playwright install chromium
# optional, for job-search Excel export
python -m pip install openpyxl
```

> Skills install and enable any dependency only with the user's permission.
