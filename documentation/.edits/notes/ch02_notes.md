## Changed to match the code

- 2.3.4 "considerably less than two hundred characters long": removed the 200-character figure. PEST++ parameter names are unlimited (stated earlier in the same section), so the figure contradicted the text.

## Removed (not in code)

- None.

## Questions for the owner

- 2.3.6: the text says zero padding applies where parameter spaces are wider than about 23 characters. In `TemplateFile::cast_to_fixed_len_string` (`model_interface.cpp`, near line 1128) padding is applied to any width whenever *fill_tpl_zeros* is true, and no 23-character threshold was found. Text left unchanged.
- 2.4.5: observation names are said to exclude only `[`, `]`, `(`, `)` and the marker delimiter. I did not verify the instruction parser for other forbidden characters (for example `!`). Text left unchanged.
- 2.4.5 and 2.4.6: whether the "dum" observation and the tab ("tn") instruction behave as described in the PEST++ instruction parser was not verified.

## Not added (parsed but unused, or debug/test hooks)

- None. The options mentioned (*fill_tpl_zeros*, *tpl_force_decimal*, *additional_ins_delimiters*, *check_tplins*) exist in the registry with the stated defaults (false, false, none, true). *tpl_force_decimal* and *additional_ins_delimiters* are documented only in prose here; the *num_tpl_ins_threads* option is not mentioned in this chapter.

## Other observations

- Typos fixed: missing full stop after "later in this manual" (2.2); "disable" to "disabled" (2.4.7); "both which" to "both of which" (2.4.7); missing "had" and missing full stop in the comma-separated example (2.4.6); "non-comma, non-delimiters" rewritten as "a comma, an additional delimiter" in the non-fixed observation description; "“++” style argument" to "“++” argument".
- 2.1 says the chapter reproduces material from the "seventh edition" of the PEST manual; the reference list should cite the matching edition.
- 2.2 cites "Doherty, 2018b" for part II of the PEST manual; check that this reference exists in the reference list.
- 2.3.4 and 2.4.5 contrast PEST name limits (12 and 20 characters) with PEST++. 2.3.8 and 2.4.7 repeat the TEMPCHEK, INSCHEK and PESTCHEK limits. This is consistent, so no change was made.
- The text near figure 2.13 refers to "all three markers" but the instruction line has two markers. This is legacy wording and was left unchanged.
- The chapter uses "you" in many legacy passages. These were left unchanged under the light-edit instruction.
- Cross-references checked: "section 3.3.5" (2.3.5) is valid ("How to Obtain Derivatives You Can Trust"). Figure references in the chapter are consistent with the figure captions.
- Figures are HTML tables with captions "Figure 2.N Text." (no period after the number), unlike the "Table N.M." convention. Left unchanged.
