## Changed to match the code
- 4.1 comment character: text had empty quotes (“”); restored “#” (Pest.cpp:600, 2837; utilities.cpp:914).
- Figures 4.12 and 4.13: comment character “~” replaced by “#”. Only “#” is recognised; “~” would be read as data.
- Figure 4.13: trailing comment removed from the “* control data keyword” header line (the header text becomes the section name, so a trailing comment would break it); comment moved to its own line.
- Figures 4.2 and 4.12: “* model inputoutput” changed to “* model input” (it is followed by “* model output”; combining both is rejected by the parser).
- 4.18.2 external-file option “missing_values” changed to “missing_value” (text and Figure 4.13); the parser accepts only “missing_value” (utilities.cpp parse_control_record).
- 4.18.2 “sep” must be a single character (code throws otherwise).
- 4.18.2 external parameter data columns: added parchglim(change_limit), scale, offset, dercom (all required by Pest.cpp) and partied (required if any parameter is tied).
- 4.18.2 added field lists for “* parameter groups external” (pargpnme, inctyp, derinc, derinclb, forcen, derincmul, dermthd; optional splitthresh, splitreldiff) and “* observation groups external” (obgnme).
- 4.18.2 added that blank lines and lines starting with “#” in external files are skipped.
- 4.17 values after a keyword are in parentheses, not “brackets”.
- 4.17 added that text after “#” on a “++” line is ignored and “++#” lines are comments.
- 4.18.1 “++ argument” changed to “keyword” for the keyword-format sentence on unrecognised entries.
- 4.6.5: NTPFLE is read (used to split a legacy “model input/output” section); text said no PEST++ program reads it.
- 4.6.10: “PESTPP-GLM suite” changed to “PEST++ suite”.
- 4.17: added Table 4.2 of general control variables (check_tplins, forgive_unknown_args, random_seed (alias rand_seed), tie_by_group, enforce_tied_bounds, par_sigma_range, ensemble_output_precision, save_dense, fill_tpl_zeros, tpl_force_decimal, additional_ins_delimiters, num_tpl_ins_threads, max_run_fail, save_all_runs, overdue_resched_fac, overdue_giveup_fac, overdue_giveup_minutes). Defaults from pest_data_structs.cpp / registry.
- 4.5 and 4.9.3: *CHECK_TPLINS* and *tie_by_group()* written as lower-case italic option names.

## Removed (not in code)
- None.

## Questions for the owner
- 4.1: the text says a “#” preceded by a space ends a data line anywhere. The parser only skips lines that start with “#” in standard sections; mid-line “#” is stripped only on “++” lines, in the keyword section and on external-file control lines. Should the text be narrowed?
- 4.6.9: “equation 3.2” does not exist in chapter 3 (the only numbered equation is 3.3; the relative-change expression in 3.2.5 is unnumbered). Number the equations in 3.2.5 or change the reference?
- 4.18: “As of version 4.3.0” cannot be verified from the code.
- 4.18.2: “parameter groups” and “observation groups” are described as optional (defaults supplied internally). Not verified; the external-file parser requires the listed columns when such a file is given.
- Table 4.2 duplicates entries in chapters 2, 5, 6 and 9 (with some default wording differences, e.g. ensemble_output_precision). Keep, or move to a reference-only list?
- Table 4.2 *save_dense*: chapter 9 says it only applies if *save_binary* is true; sweep also switches its output to .bin when save_dense is true (sweep.cpp:652). Confirm wording.
- *iteration_summary* is deprecated in the registry (false is ignored with a message) but chapter 6 still documents it as a working switch (see chapter 6 notes).

## Not added (parsed but unused, or debug/test hooks)
- *debug_parse_only* (alias *parse_only*): debug hook, though chapter 12 documents it.
- *debug_check_par_en_consistency*, *panther_debug_loop*.
- Deprecated and ignored: *upgrade_augment*, *upgrade_bounds*, *auto_norm*, *mat_inv*, *iteration_summary(false)*, SVD-assist keywords (already listed in 4.17 except *iteration_summary*).
- *svd_pack*, *max_reg_iter*, *lambdas*, *lambda_scale_fac*, *der_forgive*, *uncertainty*, *predictions/forecasts*, *parcov*, *obscov*, *base_jacobian*, *hotstart_resfile*, *jac_scale*: tagged “general” but GLM-specific in practice; documented in chapter 6, so not in Table 4.2.
- *condor_submit_file*: tagged “general”, documented as PESTPP-GLM only in 5.3.5.18.

## Other observations
- Table 4.1 lists “model input” and “model output” and says old combined sections are tolerated; the code still accepts “* model input/output”.
- 4.6.4: NPAR is the only variable read on line 3 of the control data section; NUMCOM and JACFILE (tokens 5 and 6 on the fourth line) are also read by the parser.
- Figure 4.13 uses “pest.jcb”/“ies_par_en”, which are valid keywords; “maxsing” is read via the SVD options in keyword mode.
- Chapter 4 legacy sections 4.7 to 4.16 were scanned lightly only.
