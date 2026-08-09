---
name: cover-letter
description: >
  Draft truthful, role-specific cover letters, covering letters, application
  emails and short hiring-manager outreach for UK, Australian or US jobs. Use
  when the user asks what to send with a CV, wants a letter of application or
  application email, or arrives from cv-polish or job-search with a CV
  and job description. Preserve the user's facts and adapt conventions to the
  target market.
---

# Cover Letter — Targeted Application Writer

Write persuasive, evidence-based applications. Do not merely restate the CV;
connect the candidate's strongest evidence to the role and organisation.

## Honesty principles (hard lines)

- **Never invent experience.** Every claim must rest on real information the user has provided.
- **Never overstate ability.** You may reframe or reangle, but don't turn "familiar with" into "expert in".
- **Never fabricate motivation.** If you don't know the organisation, use a sincere, general expression — don't manufacture "I've long admired your work in…".
- Where the user's description is vague, **ask first, then write.**

## Gathering information

If the environment supports interactive selection, prefer letting the user
click options. Otherwise list the options as text.

Once triggered, collect the following in order (skip anything already known):

### Step 1: Confirm the core materials

1. **Target job description (required):** ask for the JD text, a screenshot, or a link.
2. **CV (strongly recommended):** ask for the CV file or text.
   - If the user has already used cv-polish or job-search in this conversation, reuse what's already known.
   - If the user has no CV and doesn't want to provide one, collect key details by asking (see "No-CV mode").

### Step 2: Confirm preferences

3. **Output format:**
   - **Plain text** — delivered in the chat, ready to copy into an email or application form.
   - **Formatted document** — a typeset letter as HTML + PDF, matching a CV's look.
   - **Short outreach** — a concise email or hiring-manager message, normally
     80–180 words and without postal-letter formatting.
   - Unsure → ask: "Would you like this as plain text to paste into an email/application form, or as a formatted PDF letter?"
4. **Target market:** UK, Australia or US. Infer it from the role location when
   clear; otherwise ask.
5. **Organisation and recipient (optional):** ask for the organisation name and
   hiring manager's name if known. Never infer a title, honorific or gender.
6. **Vacancy source (optional):** ask where the user found the role only if the
   chosen opening will mention it.
7. **Anything to emphasise (optional):** any experience or strength the user particularly wants foregrounded.

### No-CV mode

If no CV is provided, gather the essentials by asking:

- What's your current professional status? (employed / recent graduate / changing field)
- What are the 2–3 experiences most relevant to this role? (brief descriptions are fine)
- What do you see as your biggest strength for this role?
- Any distinctive background or experience you'd like the letter to convey?

---

## Generation spec

### Structure

```
Opening (2–3 sentences)
→ State the role you're applying for and where you saw it.
→ One line on why this role/organisation genuinely interests you.
→ Keep it real — avoid empty lines like "you are a leader in your field".

Core match (4–6 sentences)
→ Pull the 1–2 experiences from the CV that best match the JD.
→ Support with specific results/figures. Don't repeat the CV verbatim — open the story up.
→ Connect explicitly to what the role needs.

Distinctive value (2–4 sentences)
→ The softer strengths a CV can't easily show.
→ E.g. a cross-disciplinary perspective, a concrete example of fast learning, a grasp of where the sector is heading.
→ This paragraph is what sets the letter apart from the CV.

Close (1–2 sentences)
→ Express interest in discussing further; concise and confident.
→ Neither over-humble nor over-confident.
```

**Length:** normally 250–400 words for a full letter; 80–180 words for short
outreach. Respect a word or character limit in the application form.

### Format and market conventions

For a formal UK or Australian cover letter, use this layout:

```
[Your name]
[Your address — optional, town/postcode is fine]
[Email] | [Phone]

[Date]

[Hiring manager's name, or a neutral greeting if unknown]
[Organisation name]

Dear [name as supplied, or "Hiring Manager"],

[Body — the four paragraphs above]

Yours sincerely,    ← if you addressed a named person
Yours faithfully,   ← if you opened with "Dear Hiring Manager" / "Dear Sir or Madam"

[Your name]
```

Use **"Yours sincerely"** for a named recipient. For an unnamed recipient, use
**"Yours faithfully"** after “Dear Sir or Madam”, or a neutral **"Kind
regards"** after “Dear Hiring Manager”. Do not invent `Mr`, `Ms`, `Mrs`, `Dr` or
another title.

Use UK/Australian spelling and `DD Month YYYY` for UK/Australian applications.
Use American spelling and `Month DD, YYYY` for US applications. For a US letter,
use a conventional neutral closing such as `Sincerely` or `Best regards`.

---

## Quality standards

### Must do

- Every claim is backed by a specific fact from the user's CV/experience.
- Shows understanding of what the role actually needs — not generic "I'm a great candidate".
- Professional but warm in tone, with genuine personality.
- Reads as written for this role, not pulled from a template library.

### Must never appear

- Empty filler: "I am a hard-working, motivated team player."
- CV restatement: copying experience across word-for-word.
- False motivation: inventing knowledge of the organisation (unless the user has confirmed it's true).
- Over-humility: "Although I lack experience, I'm willing to learn."
- Over-confidence: "I am the best candidate for this role."
- Market-inconsistent terminology, spelling, dates or sign-offs.

### Bonus points

- If the organisation is known and the user wants tailoring, consult current,
  preferably first-party information about its products, work or stated values.
  Distinguish sourced facts from inference and do not manufacture enthusiasm.
- If the user has a cross-disciplinary background, draw out its distinctive value for this role.
- If the user is changing field, focus on "why the change" and "why they can make it".

---

## Output and iteration

### Plain text mode

Deliver the letter directly in the conversation so the user can copy it in one go.

### Formatted document mode

Produce a typeset letter as HTML + PDF. If `cv-polish` was used, match its visual
style and market paper size so the letter and CV form a set. Otherwise use a
clean, single-column business-letter layout. HTML-escape user content, render
the PDF, inspect every page and verify extractable text before delivery. If the
environment cannot perform a check, disclose that limitation.

### Short outreach mode

Write a subject line when appropriate, a direct opening, one or two specific
match points, and a low-pressure call to action. Do not add postal addresses or
formal-letter scaffolding. Never imply an existing relationship with the
recipient.

### User confirmation

After generating, proactively ask:

> "Here's your cover letter — anything you'd like to adjust? For example, emphasising a different angle, adding or trimming an experience, or shifting the tone."

Support multiple rounds of revision until the user is happy.

---

## Working with other skills

- **From cv-polish:** the full CV content already exists — pull the best-matching experiences straight from it, and match the document styling if producing a formatted letter.
- **From job-search:** a JD and provisional match assessment may already exist — open or obtain the full advert before making detailed claims.
- **Standalone:** the user supplies the JD and CV directly (or via the questions above).
