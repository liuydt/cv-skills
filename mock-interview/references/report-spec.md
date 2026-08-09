# Interview report structure and HTML design specification

> You must read this file before generating the report to get the report structure template, the report rules, the output method and the HTML design specification.

## Contents

- Report structure
- Report rules
- Scoring and recommendation rubric
- Output method
- HTML design specification

## Report structure

```
📋 Mock Interview Report

━━━━━━━━━━━━━━━━━━━━━━
🎯 Overall assessment
━━━━━━━━━━━━━━━━━━━━━━

Overall score: XX / 100
Practice assessment: ⭐ Strong performance / ✅ Interview-ready with refinements / ⚠️ Targeted practice needed / ❌ Material gaps to address
Summary: (2–3 sentences identifying the biggest strength and the most important area to improve)

━━━━━━━━━━━━━━━━━━━━━━
📊 Competency scores
━━━━━━━━━━━━━━━━━━━━━━

Professional ability   ████████░░  8/10
Communication          ██████░░░░  6/10
Logical thinking       ███████░░░  7/10
Adaptability           █████░░░░░  5/10
Role/team alignment    ████████░░  8/10
Growth potential       ███████░░░  7/10

━━━━━━━━━━━━━━━━━━━━━━
📝 Stage-by-stage feedback
━━━━━━━━━━━━━━━━━━━━━━

[Stage X: XX interview] Stage score: XX/100

Q1: [interview question]
Your answer: [summary of the user's original answer]
Score: X/10
✅ Strengths: ...
⚠️ Weaknesses: ...
💡 Suggested improvement: ...
📝 Model answer: (an improved version built from the user's own experience, not a generic template)

Q2: ...

━━━━━━━━━━━━━━━━━━━━━━
📚 Full question set
━━━━━━━━━━━━━━━━━━━━━━

(All questions collected together + the key thing each one assesses, to make revision easy)

━━━━━━━━━━━━━━━━━━━━━━
🎯 Preparation action list
━━━━━━━━━━━━━━━━━━━━━━

1. The top 3 questions that most need work + specifically how to improve them
2. Phrasing improvements (which expressions could be better)
3. Recommended extra knowledge/material to prepare
```

## Report rules

- **Model answers must be personalised**: build them from the real experience in the user's CV, not from a generic template.
- **Scores must be differentiated**: genuinely good gets 9–10, average gets 5–6, poor gets 3–4. Don't cluster everything at 7–8.
- **Weakness analysis must be specific**: don't say "the answer wasn't specific enough"; say "you mentioned the XX project but didn't explain your specific role and contribution, so the interviewer will read it as a team result rather than your own".
- **Suggestions must be actionable**: don't say "prepare more"; say "use the STAR method to restructure this story: the Situation is XX, the Task is XX...".
- **Skipped questions are not scored**: mark them `Not attempted` and exclude
  them from averages. Never create a model answer that invents candidate facts.
- **Assess only relevant evidence**: do not score accent, disability-related
  communication patterns or any protected/personal characteristic.

## Scoring and recommendation rubric

Score each attempted answer from 1–10 using four equally weighted checks:
relevance to the question, specificity/evidence, reasoning/structure and clear
communication. Record a short justification for each score.

For each competency, average only the attempted questions mapped to it. Compute
the overall score as the mean of available competency scores multiplied by 10;
round once at the end. If fewer than three competencies have evidence, mark the
overall score `Insufficient evidence` instead of manufacturing a number.

Use these labels only as rehearsal feedback:

| Overall score | Practice label |
|---------------|----------------|
| 85–100 | Strong interview performance |
| 70–84 | Interview-ready with refinements |
| 50–69 | Mixed; targeted practice needed |
| Below 50 | Material gaps to address |

Do not use “hire/no hire” labels or imply that the result predicts an employer's
decision.

## Output method

Output the report directly in the conversation. Once it's done, proactively ask the user:

> "Would you like me to turn the interview report into a polished HTML page? You can open it in a browser, screenshot it or share it."

If the user agrees, generate a **single-file HTML report** (all CSS inline, no external dependencies), saved to a `test-output/` folder in the current directory or a directory the user specifies.

## HTML report design specification

**Overall style**: a clean, editorial, magazine feel with generous white space and a card-based layout.

**Colour system (CSS variables)**:
```css
--ink: #1a1f2e;          /* primary text */
--ink-light: #4a5568;    /* secondary text */
--ink-muted: #718096;    /* muted text */
--accent: #2d6b5f;       /* theme colour (deep green) */
--accent-light: #e8f4f0; /* light theme tint */
--accent-warm: #d4a853;  /* warm gold (decorative) */
--blue: #3b82f6;         /* suggestions/tips */
--red: #ef4444;          /* gaps/shortfalls */
--green: #22c55e;        /* matches/strengths */
--orange: #f59e0b;       /* warnings/medium */
--bg: #f8f9fa;           /* page background */
--card: #ffffff;         /* card background */
--border: #e5e7eb;       /* borders */
```

**Fonts**: use a clean system font stack — `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif` for body text, with an optional serif stack (`Georgia, "Times New Roman", serif`) for headings.

**Page layout**:
- Max width 860px, centred, `padding: 0 20px`
- Header: dark gradient background (`#1a1f2e → #2d3748`), 16px rounded corners (top only), white text
- Body: white cards, 16px rounded corners (bottom only), sections separated by a 1px border

**Required modules**:
1. **Header**: report-type badge + title + candidate / target role / company details + date
2. **Overall assessment**: an SVG ring progress indicator (overall score), with the practice-assessment badge + summary on the right
3. **Six competency cards**: professional ability, communication, logical thinking, adaptability, role/team alignment and growth potential — one card per dimension, each with a gradient progress bar (≥8 green / 5–7 orange / <5 red) + a comment
4. **Stage-by-stage feedback**: one large card per stage, containing one sub-card per question with: the question, a summary of the user's answer, a score badge, strengths (green background), weaknesses (red background), suggested improvement (blue background) and the model answer (light grey background with a left vertical-line accent)
5. **Full question set**: a table collecting all questions + the key thing each assesses
6. **Preparation action list**: numbered cards — top 3 improvement areas + phrasing improvements + recommended material to prepare

**Component style notes**:
- Cards: `border-radius: 12px`, `1px solid var(--border)`, light grey background `var(--bg)`
- Progress bars: 8px height, 4px corner radius, gradient fill
- Score badges: 8px corner radius, the matching colour as a light background + dark text (e.g. `8/10` on a green tint, `5/10` on an orange tint)
- Section headings: a 4px left vertical-line accent (`var(--accent)`), serif font
- Model-answer block: a 3px left vertical line (`var(--accent)`), `padding-left: 16px`, light grey background
- Ring progress indicator: SVG via `stroke-dasharray/offset`

**File name**: `{candidate-name}-mock-interview-report.html`
