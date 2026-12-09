# Editing guide: PEST++ users manual

You are editing ONE OR MORE CHUNKS of the PEST++ users manual (markdown). The manual was
written by many authors. The owner wants consistent style and format throughout, concise
language, and text that reflects the options actually implemented in the code.

## Files and workflow

- Input chunks: `documentation/.edits/chunks/<name>.md` (read-only; do not edit these).
- First copy each assigned chunk to `documentation/.edits/chunks_out/<name>.md` (create the
  folder if needed), then edit the copy with str_replace. Never edit
  `documentation/pestpp_users_manual.md`, `documentation/pestpp_users_manual_edited.md` or
  the source code.
- Write notes to `documentation/.edits/notes/<name>_notes.md` (create the folder if needed).
  Use these headings: `## Changed to match the code`, `## Removed (not in code)`,
  `## Questions for the owner`, `## Not added (parsed but unused, or debug/test hooks)`,
  `## Other observations` (for example, broken or missing references, heading changes you would
  propose). Each item is one line with the line context or option name.
- Full chapter/section heading list (for validating cross-references):
  `grep -nE "^#{1,4} " documentation/pestpp_users_manual_edited.md`.
- Chapters 13 (MOU) and 14 (SQP) are already edited. Read `documentation/.edits/chunks/ch13.md`
  and `ch14.md` for the target style (tables, captions, equations, wording).
- A script produces a word-level redline of old vs new, so do NOT reflow, re-wrap or reword
  sentences that are already fine. Keep the source's one-paragraph-per-line structure. Minimal
  diffs where the text is acceptable; rewrite only to fix correctness, clarity, concision,
  grammar or consistency.

## Style rules

1. British spelling (optimise, behaviour, realisation, modelling, regularisation, centre).
   A script will also convert spelling afterwards, so do not spend effort on it, but write new
   text in British English. Never change spelling inside file names, option names, code
   identifiers, URLs, quoted titles in references, or PEST control-file keywords/section names.
2. Concise, plain, technical. Remove filler, hedging, chatty asides, marketing words
   (sophisticated, robust, powerful, intelligent), analogies, and "we"/"you" chat. Prefer active
   voice and one idea per sentence. Fix typos, broken sentences, wrong word order.
3. Do not change technical meaning. If text contradicts the code, the code wins: fix the text
   and log it under "Changed to match the code". If you are unsure what the code does or what
   the authors meant, do NOT guess. Leave the text and log a question.
4. Control variables: PEST++ options are italic and lower case, with the default in
   parentheses only in tables, for example `*opt_risk(0.5)*`. In prose use `*opt_risk*`.
   Legacy PEST control-file variables (NOPTMAX, PHIREDSWH, ...) stay upper case, not italic,
   as the manual already does.
5. Control-variable tables use columns Variable | Type | Role. Type words: integer, real, text,
   Boolean, unsigned integer. (The IES chapter uses HTML tables: keep the HTML structure but
   use the same type words.) A caption sits below each table: `Table N.M. Text.` (capital T,
   period after the number). Intro text above a control-variable table says defaults are in
   parentheses after the name.
6. Cross-references: `section 9.2.7`, `chapter 5`, `equation 6.2`, `Table 13.2`. Check every
   cross-reference against the heading list and fix wrong targets.
7. Equations: keep the manual's convention: HTML `<sub>`/`<sup>`, italic variables, equation
   number in parentheses at the end of the line, referred to as "equation 6.2".
8. Do NOT change: heading text or `<a id=...>` anchors (propose changes in notes), images,
   the table of contents, licence text, acknowledgement names, the reference list contents,
   code blocks and file listings (unless the content is wrong against the code).
9. Keep markdown/HTML valid. Do not leave empty headings. Do not add new sections unless
   needed to document a real option that has no home; then add a table row, not a section.

## Checking against the code

All options are registered in `src/libs/pestpp_common/pest_options_registry.cpp` (name,
aliases, type, tool group tag such as glm, ies, opt, sqp, mou, da, gsa, sweep, panther,
general). Defaults are set in `src/libs/pestpp_common/pest_data_structs.cpp` (default-setting
function near lines 2300-2750) and parsing is in the same file (around lines 400-2100). The
behaviour is in the tool sources (`SVDSolver.cpp`, `EnsembleMethodUtils.cpp`, `constraints.cpp`,
`MOEA.cpp`, `SQP.cpp`, `src/programs/*`).

For every option in your chapter's tables and prose: verify name, default, type, valid values
and described behaviour. Then check the registry for options of this tool that the chapter does
not mention.

- Option in manual but not in code: remove it from the text and log it ("Removed").
- Real option in code but missing from the manual: add a concise table row (or a sentence
  where the chapter documents options in prose) and log it.
- Option that is parsed but never used by the program, or that the code rejects: do not add;
  log under "Not added".
- Debug/test hooks (`*_debug_*`, `panther_debug_loop`, `debug_check_par_en_consistency`):
  do not add; log under "Not added".
- Be critical: flag statements that look outdated, contradictory, or unverifiable. Fix them
  when the code settles the question; otherwise log a question.

## Finishing

Reply with at most 250 words: what you changed by category, the number of questions logged, and
anything the owner must decide. Do not paste the chapter.
