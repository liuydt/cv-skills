# Excel export specification

> When the user wants to export or append to an Excel table, read this file
> first.

Use the environment's spreadsheet capability when available. Otherwise check
whether `openpyxl` is installed before generating the `.xlsx`; ask permission
before installing anything. Use the following 14 columns:

| Column | Description |
|--------|-------------|
| No. | Sequence number |
| Match | 🟢 Strong match / 🟡 Reasonable match / 🟠 Worth a try |
| Role | Job title |
| Company | Company name |
| City | Location |
| Salary | Salary range |
| Experience | Years of experience required |
| Date posted | Posting date from the full advert when available (prefer ISO `YYYY-MM-DD`); otherwise `⏳ Unconfirmed` |
| Match points | Skills/experience from the CV that match |
| Visa/sponsorship | ✅ Sponsorship offered / ❓ Not stated / ❌ Local right-to-work only |
| Tags | Hybrid / remote / large employer / multinational, etc. |
| Source | Seek AU / LinkedIn / Indeed, etc. |
| Link | Job-detail URL |
| Notes | Extra information (e.g. "urgent", "explicitly mentions X") |

**Source of the visa/sponsorship column:**
- The job description explicitly mentions `visa sponsorship`, `sponsor`, `h1b`,
  `skilled worker visa`, `482 visa`, etc. → mark ✅
- The job description states `must have working rights`, `permanent resident
  only`, `citizen only`, etc. → mark ❌
- The job description doesn't mention visas at all → mark ❓

**Excel formatting requirements:**
- Header row: bold white font + blue background (`#4472C4`) + centred
- 🟢 rows: light-green fill (`#E8F5E9`)
- 🟡 rows: light-yellow fill (`#FFF8E1`)
- 🟠 rows: light-orange fill (`#FFF3E0`)
- Link column: blue, underlined font
- Freeze the top row + enable the autofilter
- Column widths: `[5, 10, 40, 18, 18, 16, 10, 12, 36, 14, 18, 14, 32, 30]`
- Filename: `job_search_results_COUNTRY-CITY_DATE.xlsx`
  (e.g. `job_search_results_AU-Sydney_20260609.xlsx`)

**Append mode is supported:**

If an Excel file already exists (e.g. the user asks to "add the LinkedIn results
too"), use `load_workbook` to append:

```python
from openpyxl import load_workbook
wb = load_workbook("existing_file.xlsx")
ws = wb.active
# Continue the No. column from ws.max_row
# After appending new rows, set the fill colour and font row by row
# Update the range in ws.auto_filter.ref
wb.save("existing_file.xlsx")
```

When appending, take care to:
- Continue the No. column from the existing maximum number
- Deduplicate: check whether the role name + company name already exists to
  avoid adding duplicates
- Distinguish the source (e.g. "LinkedIn · batch 2" vs "LinkedIn" vs "Indeed")
