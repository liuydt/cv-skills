# Design System — 6 CV templates

This file defines the visual spec for the 6 CV templates. When generating an
HTML CV, follow the spec for the template the user chose.

## Contents

- Common specification
- Custom accent colours
- Template 01: Editorial
- Template 02: Minimal
- Template 03: Sidebar Navy
- Template 04: Sidebar Charcoal
- Template 05: Dark Header
- Template 06: Elegant

Structure/code reference: `templates/cv-template.html` (full Editorial
implementation).

No template includes a photo — UK, Australian and US employers prefer photo-free
CVs and ATS systems mishandle images.

---

## Common spec (all templates)

### Paper & page

- Format: A4 (210mm × 297mm) for UK/Australia; US Letter
  (8.5in × 11in) for the US
- Normal maximum: 2 pages for standard commercial applications. Do not force
  academic, medical or other long-form CVs into this limit.
- HTML container max width: 800px (for on-screen preview)

### Type scale

| Element | Size |
|---------|------|
| Name | 36px, font-weight: 700 |
| Role title | 17px, font-weight: 600 |
| Section title | 15px, font-weight: 700 |
| Personal profile | 14px, font-weight: 300, line-height: 1.7 |
| Job/project title | 15px, font-weight: 600 |
| Company name | 13.5px, font-weight: 300 |
| Date | 12px, font-style: italic |
| Bullet text | 13px, font-weight: 300, line-height: 1.6 |
| Project description | 13px, font-weight: 300 |
| Skill tag | 10px, font-weight: 500 |
| Contact details | 13px, font-weight: 400 |

> Sidebar templates (Navy / Charcoal) have limited width — text in the sidebar
> may be reduced by 1–2px.

### Spacing

| Element | Spacing |
|---------|---------|
| Page top/bottom margin | 36px |
| Page left/right margin | 44px |
| Section gap | 20–24px |
| Section title to content | 14px |
| Job/project entry gap | 16px |
| Bullet gap | 1–4px |
| Body line-height | 1.55–1.7 |

### Export, edit and save controls (every template must include)

- A fixed export bar at the top (`.export-bar`), dark semi-transparent
  background.
- **Export-PDF button**: accent-coloured, calls `window.print()` (native browser
  print → selectable, searchable, real-text PDF).
- **Edit-mode button** (`.edit-btn`): toggles in-browser editing, click again to
  exit. Needs `white-space: nowrap; flex-shrink: 0` so the label doesn't wrap.
- **Save-edited-HTML button**: downloads the current DOM after ending edit mode
  so browser edits persist and can be used by `generate_pdf.py`.
- Set the print hint to A4 for UK/Australia or Letter for the US, with margins
  `None` and background graphics enabled.
- **Do not use html2pdf.js** (it produces an image-based PDF whose text can't be
  selected).

### Edit-mode styling

```css
.cv.editing {
  overflow: visible; /* expands as content grows, no truncation */
}
```

In edit mode the user can change the text directly; as content grows the later
sections push down automatically. The edit button is hidden when printing
(`@media print { .edit-btn { display: none !important; } }`).

### Export, edit and save JS (common to all templates)

```javascript
function toggleEdit() {
  var cv = document.querySelector('.cv');
  var btnText = document.getElementById('editBtnText');
  var isEditing = cv.contentEditable === 'true';
  if (isEditing) {
    cv.contentEditable = 'false';
    cv.classList.remove('editing');
    btnText.textContent = 'Edit mode';
  } else {
    cv.contentEditable = 'true';
    cv.classList.add('editing');
    btnText.textContent = 'Exit editing';
  }
}
function exportPDF() {
  var cv = document.querySelector('.cv');
  if (cv.contentEditable === 'true') {
    cv.contentEditable = 'false';
    cv.classList.remove('editing');
    document.getElementById('editBtnText').textContent = 'Edit mode';
  }
  window.print();
}

function saveEditedHTML() {
  var cv = document.querySelector('.cv');
  cv.contentEditable = 'false';
  cv.classList.remove('editing');
  document.getElementById('editBtnText').textContent = 'Edit mode';
  var source = '<!DOCTYPE html>\n' + document.documentElement.outerHTML;
  var blob = new Blob([source], {type: 'text/html;charset=utf-8'});
  var link = document.createElement('a');
  link.href = URL.createObjectURL(blob);
  link.download = document.title.replace(/[^a-z0-9_-]+/gi, '-') + '.html';
  link.click();
  URL.revokeObjectURL(link.href);
}
```

### Print styles (every template must include)

```css
@page {
  size: [A4 or Letter];
  margin: 0;
}

@media print {
  html, body {
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
    background: [template background] !important;
  }
  .export-bar { display: none !important; }
  .cv {
    margin: 0;
    box-shadow: none;
    max-width: 100%;
    background: [template background];
  }
  .section { animation: none; }

  /* Pagination — .job and .section may break across pages to avoid big gaps */
  .edu-item, .skills-grid, .job-header {
    page-break-inside: avoid;
    break-inside: avoid;
  }
  /* Titles must not be stranded at the foot of a page */
  .section-title, .job-header {
    page-break-after: avoid;
    break-after: avoid;
  }
  .job-bullets li, .summary {
    page-break-inside: avoid;
    break-inside: avoid;
  }
  /* Templates that add their own blocks (e.g. project cards) must apply the
     same page-break rules to those elements. */

  /* Two-page compression: add font/spacing reductions here if it overruns. */
  /* Body text must not drop below 11px. */
}
```

> `[template background]` is the chosen template's background: Editorial
> `#faf9f7`, Minimal `#ffffff`, Sidebar Navy/Charcoal main area `#ffffff`,
> Dark Header `#ffffff`, Elegant `#fcfcfa`.

### Fonts and external dependencies

Prefer system font stacks, or self-host any web font locally alongside the CV.
Do not make a generated CV depend on Google Fonts or another remote service:
network failure can change
line wrapping, pagination and appearance during PDF generation. Treat named web
fonts below as stylistic preferences and provide metrically sensible local
fallbacks.

---

## Custom accent colour

If the user has a preferred colour, keep the chosen template and swap the accent:
- `--accent`: main accent.
- `--accent-light`: a lighter version (for tag backgrounds etc.), usually the
  main colour at reduced opacity or lightened.
- Keep the other colours (text, background, border) at the template default.

| Colour | --accent | --accent-light |
|--------|----------|----------------|
| Navy | `#2d4a7a` | `#e8eef6` |
| Deep red | `#8b3a3a` | `#f5e8e8` |
| Plum | `#5a3e7a` | `#f0e8f5` |
| Amber | `#b8860b` | `#faf3e0` |
| Coral | `#cd5c5c` | `#fceaea` |

---

## Template 01: Editorial

**Keywords**: classic, literary, warm
**Suits**: creative, cultural, education roles
**Layout**: single column

### Fonts

```css
--serif: Georgia, 'Times New Roman', serif;
--sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
```

- Titles/name/section titles: `var(--serif)`
- Body/description/bullets: `var(--sans)`

### Colours

```css
:root {
  --ink: #1a1f2e;
  --ink-light: #4a5568;
  --ink-muted: #718096;
  --accent: #2d6b5f;
  --accent-light: #e8f4f0;
  --accent-warm: #d4a853;
  --cream: #faf9f7;
  --card: #ffffff;
  --border: #e2e0dc;
  --border-light: #f0eee9;
}
```

### Signature elements

- Page background: cream `#faf9f7`.
- Top decorative bar: 4px-high gradient (accent → accent-warm → accent).
- Section titles: 20px `accent-warm` rule on the left + uppercase + 4px tracking.
- Project cards: white background + 3px `accent` left border.
- Bullet marker: ▸ (accent colour).

---

## Template 02: Minimal

**Keywords**: restrained, whitespace, content-first
**Suits**: tech, design, multinationals
**Layout**: single column

### Fonts

```css
--sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
```

- All text uses `var(--sans)`, no serif.
- Name just larger and bolder, no extra decoration.

### Colours

```css
:root {
  --ink: #111111;
  --ink-light: #777777;
  --ink-muted: #cccccc;
  --accent: #111111;       /* minimal uses black as the accent */
  --accent-light: #f5f5f5;
  --bg: #ffffff;
  --border: #e5e5e5;
  --border-light: #f5f5f5;
}
```

### Signature elements

- Page background: pure white `#ffffff`.
- No top decorative bar.
- Dividers: 0.5px `#e5e5e5`, very fine.
- Section titles: no rule, plain uppercase + 3px tracking, black.
- Project cards: no background, 0.5px bottom divider.
- Skill tags: 0.5px border, no background.
- Sub-line under the role title in light grey, letter-spacing 3px.

---

## Template 03: Sidebar Navy

**Keywords**: structured, dense, professional
**Suits**: technical, product, roles needing lots of skills shown
**Layout**: two columns (left 34% navy sidebar + right 66% white main area)

### Fonts

```css
--sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
```

- All sans-serif, modern.

### Colours

```css
/* Sidebar */
--sidebar-bg: #1e293b;
--sidebar-text: #cbd5e1;
--sidebar-heading: #60a5fa;
--sidebar-tag-bg: rgba(96, 165, 250, 0.15);
--sidebar-tag-text: #93c5fd;
--sidebar-border: #334155;

/* Main area */
--ink: #1e293b;
--ink-light: #64748b;
--ink-muted: #999999;
--accent: #60a5fa;
--bg: #ffffff;
--border: #eeeeee;
```

### Signature elements

- Left sidebar: navy `#1e293b` background, holds contact details, skill tags,
  languages, education.
- Right main area: white, holds experience and projects.
- Sidebar section titles: blue `#60a5fa`, uppercase + 0.5px bottom divider.
- Main section titles: navy, 1px bottom divider.
- Skill tags: translucent blue background.

---

## Template 04: Sidebar Charcoal

**Keywords**: steady, serious, formal
**Suits**: management, finance, consulting
**Layout**: two columns (left 33% charcoal sidebar + right 67% white main area)

### Fonts

```css
--sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
```

### Colours

```css
/* Sidebar */
--sidebar-bg: #2c2c2c;
--sidebar-text: #cccccc;
--sidebar-heading: #999999;
--sidebar-tag-bg: rgba(255, 255, 255, 0.1);
--sidebar-tag-text: #dddddd;
--sidebar-border: #444444;

/* Main area */
--ink: #2c2c2c;
--ink-light: #666666;
--ink-muted: #999999;
--accent: #2c2c2c;        /* charcoal itself as the accent */
--bg: #ffffff;
--border: #eeeeee;
```

### Signature elements

- Left sidebar: charcoal `#2c2c2c` background.
- More restrained than Sidebar Navy, no colour accent.
- Sidebar section titles: light grey `#999`, divider `#444`.
- Main section titles: charcoal `#2c2c2c`, bold, bottom divider.
- Skill tags: white translucent background.

---

## Template 05: Dark Header

**Keywords**: bold, modern, high impact
**Suits**: internet, start-ups, marketing/operations
**Layout**: single column, dark block at the top

### Fonts

```css
--sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
```

### Colours

```css
/* Header */
--header-bg: #1a1a2e;
--header-text: #ffffff;
--header-muted: rgba(255, 255, 255, 0.45);

/* Body */
--ink: #1a1a2e;
--ink-light: #555555;
--ink-muted: #888888;
--accent: #1a1a2e;
--accent-light: #f0f0f8;
--bg: #ffffff;
--border: #f0f0f0;
```

### Signature elements

- Header: dark `#1a1a2e` block, white text, name + role + contact details.
- Section titles: dark pill (`display: inline-block; padding: 1.5px 8px;
  border-radius: 8px; background: #1a1a2e; color: #fff`).
- Project cards: 0.5px bottom divider.
- Skill tags: light blue-grey background `#f0f0f8`.

---

## Template 06: Elegant

**Keywords**: refined, traditional, academic
**Suits**: academia, executives, traditional sectors (law, finance)
**Layout**: single column, centred and symmetrical

### Fonts

```css
--serif: Georgia, 'Times New Roman', serif;
--sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
```

- Titles/name/section titles: `var(--serif)`.
- Body/description/bullets/tags: `var(--sans)`.
- Serif-led overall.

### Colours

```css
:root {
  --ink: #222222;
  --ink-light: #777777;
  --ink-muted: #999999;
  --accent: #222222;        /* black as the accent, no colour */
  --accent-light: #f5f5f5;
  --bg: #fcfcfa;
  --border: #e8e6e2;
  --border-light: #d0ccc5;
}
```

### Signature elements

- Page background: warm white `#fcfcfa`.
- Name: centred, 4px tracking.
- Role: centred, italic.
- Contact details: centred.
- Header foot: 1.5px solid divider.
- Section titles: centred + decorative rules either side (`::before` / `::after`
  horizontal lines).
- Project cards: white background + 0.5px border, with padding.
- Skill tags: 0.5px border, no background.
- Personal profile: centred + italic.
