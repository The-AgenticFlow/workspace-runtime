# Format-specific content and inspection checks

Apply the section matching the requested file. These are output checks, not a
mandatory library, aspect ratio, palette or provider. Use actual available tools
and the common [artifact loop](artifacts.md).

## Word

Read the supplied document/template before editing; preserve relevant styles,
headers/footers, numbering, tables, tracked changes and editable structure. Use
semantic heading/list styles rather than manually typing repeated visual markers.
Check requested sections and source facts, references and table contents after
saving. Render and inspect every final page for broken numbering, overflow,
clipped cells, orphan headings, unreadable footnotes and missing glyphs. Reopen
the saved DOCX and correct defects before delivery. An XML/package edit or text
extraction alone does not verify Word layout or preserve signatures automatically.

## Spreadsheets

Bind source tables to actual units, periods, identifiers and missing-data semantics.
Preserve input cells separately from derived values where useful. Use formulas
when the workbook should remain recalculable, rather than hardcoded computed
answers; literal source values remain legitimate inputs. Do not invent zero for
missing values, mix currencies/periods or omit records to make a chart look clean.

Validate source row counts/totals, representative edge rows, references/ranges,
duplicates and denominators. Recalculate through an actual compatible engine and
inspect saved calculated values, including errors and representative formulas.
Writing formula text is not recalculation; a library that preserves formulas may
not evaluate them. If no engine is available, report formulas/cached results as
unverified rather than replacing them with constants just to hide errors.

Inspect populated/used ranges, number/date/percent formats, chart data/labels,
filters, frozen headings and print/export layout as relevant to the request.
Correct visible clipping, wrong units or chart ranges and repeat content/render
checks. Do not certify budgets or totals merely because the workbook opens.

## Slides

Use the actual requested deck/template and aspect ratio; do not impose 16:9 or a
new visual system on an existing deck. Build a reader-appropriate narrative from
verified sources, keeping titles, chart values, labels and version/date claims
accurate. Preserve editable elements and notes when requested.

Render and inspect every final slide. Check overlap/clipping, font substitution,
image resolution, contrast, chart legends, alignment and content completeness.
Verify charts/numbers against source, not only their visual polish. Repair the
actual deck/source and re-render affected slides; a thumbnail or successful save
does not establish a readable full-size deck.

## PDF

For references, inspect relevant full pages, headings, tables and footnotes; text
extraction alone can lose reading order or table meaning. For output, verify saved
page count, text/source facts and legibility. Render and inspect every final page
for overlap/clipping, missing glyphs, broken tables/charts and unreadable links or
footnotes. Correct and re-render defects before claiming ready.

Use searchable text where required/possible; do not mistake an OCR guess for the
source. Preserve interactive fields and signed content when that is part of the
request, and verify actual saved field values as well as rendered appearances.
Watermarks, passwords or signatures are separate requested controls; never add
those automatically or call a generated file secure/tamper-proof by default.
