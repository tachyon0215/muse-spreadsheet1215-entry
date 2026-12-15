# Candidate comparison — One Spreadsheet Formula That Saves an Hour

Gate: entry.txt must be UTF-8 text of 1–1000 characters.
Judge criteria, in order: (1) one reusable formula + tiny example table +
when-to-use line + error checklist; (2) the formula works exactly as written
and returns the result the example shows; (3) it saves real manual work
(replaces many steps / a long drag-down / a repeated chore); (4) the example
table is small and clear; (5) the checklist catches real traps, each with a fix.

## Candidate A — per-row group total in Google Sheets (SELECTED)
`=ARRAYFORMULA(IF(A2:A="","",SUMIF(A2:A,A2:A,B2:B)))` in C2 fills the whole
column: every row shows its group's grand total.
- Works exactly as written: SUMIF with a range as its criteria returns one
  sum per row in Sheets; the example's results (150 / 80 / 150) check out.
- Saving: replaces sort → unique list → one SUMIF per name → lookup back,
  and kills the drag-down over hundreds of rows. One paste, done.
- Example: 3 rows, readable at a glance. Checklist covers text-numbers,
  range creep/header inclusion, blank rows, and the Excel 365 variant.

## Candidate B — XLOOKUP with a fallback message
`=XLOOKUP(E2,$A$2:$A$500,$C$2:$C$500,"not on list")`
- Works as written, but it fills one lookup cell, not a whole chore: the
  reader still repeats it per question, so the hour saved is weaker (crit. 3).
- Needs a separate lookup-value cell, which makes the tiny table less clear.

## Candidate C — QUERY summary pivot
`=QUERY(A2:C,"SELECT A, SUM(C) GROUP BY A LABEL A 'Rep', SUM(C) 'Total'",0)`
- Powerful, but criterion 2 is fragile: the quoted query string breaks with
  locale separators, header guesses and column-letter slips — exactly the
  traps this contest punishes. The example also needs a second output table,
  so the rule reads less clearly than A's in-place column.

## Candidate D — UNIQUE/FILTER dedupe list
`=UNIQUE(FILTER(A2:A,A2:A<>""))`
- Works, but on its own it only lists names; the totals still need a second
  formula, so it is not one formula that hands back the hour.

## Selection
Candidate A: it is the only candidate that is one paste, provably returns
the example's numbers, and removes an entire recurring chore (group totals
for a whole log) instead of a single lookup or a fragile query string.
