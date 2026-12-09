# Notes: ch05 (running PEST++ programs), ch06 (PESTPP-GLM), ch07 (PESTPP-SEN)

Registry groups checked: panther, general, glm, gsa.

## Changed to match the code

### ch05
- 5.3.5.6 *panther_agent_restart_on_error*: default is false (registry and `pest_data_structs.cpp`), text said true. Rewrote to say it is activated with `(true)`.
- 5.3.5.7 *panther_agent_no_ping_timeout_secs*: default is -1 (check disabled when <= 0), text said 300.
- 5.3.5.15 *panther_master_timeout_milliseconds*: default is -999, meaning an adaptive timeout of at most 500 ms from the average run time (`get_current_sleep_timeout_milliseconds`). A positive value is used as fixed. Text said default 500.
- 5.3.5.16 *panther_master_echo_interval_milliseconds*: default is 1000, text said 500. Fixed the broken italics in the name.
- 5.3.5.13 *panther_poll_interval*: type is real (registry DOUBLE), text said integer.
- 5.3.5.3 *overdue_giveup_fac*: default 2.0 applies to PESTPP-IES, -DA, -MOU and -SQP (`apply_tool_defaults`), text said IES only.
- 5.3.5.5 *max_run_fail*: default 1 applies to PESTPP-IES, -DA, -MOU and -SQP, text said IES only. Replaced "PESTPP-WRK" with "the agent".
- 5.3.5.20 reference to the observation data section: "section 9.2.7" changed to "section 4.11".
- pest.stp value 5 text: reference "section 5.3.5" changed to "section 5.3.5.20".
- 5.3.5.1 preemption list: added *panther_worker_status_file* (real panther option, was only in 5.3.5.22).

### ch06
- 6.2.4 default *lambdas*: text gave `0.1, 1, 10, 100, 100`; code is `0.1, 1, 10, 100, 1000`.
- 6.2.4 default *lambda_scale_fac*: text gave `0.9, 0.8, 0.7, 0.5`; code is `0.75, 1.0, 1.1` (Table 6.2 already had this).
- 6.2.4 and Table 6.2 *lambdas*: the lambda list is only extended when *lambdas* was not supplied by the user (`SVDSolver.cpp`, "Not adjusting lambda_vec"). Text said a user-supplied list with more than one value is expanded. The shift is by a factor of 10, with the opposite end member dropped.
- 6.2.4 *glm_hp_lambdas* in serial: "3 lambdas and scale 1" applies when the run manager is not PANTHER (code message), reworded.
- 6.2.7 and Table 6.2 ensemble file names: code writes `case.N.post.paren.csv|jcb` and `case.N.post.obsen.csv|jcb`. Text had `case.N.paren.csv`, `case.N.obsen.csv`, `case.obs.csv`, `case.par.csv`. Table 6.1 rows renamed (`caseN.post.paren.csv` to `case.N.post.paren.csv`; `.jcb` rows now say binary, not CSV; `case.N.fosm_reweight.rei`; `case.N.post.cov`).
- 6.2.10, Table 6.1 and Table 6.2 *iteration_summary*: `case.upg.csv` is opened unconditionally (`prepare_upgrade_summary_files`), so the flag only controls `.ipar`, `.iobj`, `.isen`, `.rid`. See question below.
- 6.3.2 NUMSING changed to MAXSING (the variable in the SVD section, as in 6.2.5).
- Table 6.2 types: *glm_hp_lambdas* and *glm_panther_lambdas* are Boolean (text said string); *glm_normal_form* is text; *glm_irls_eps* is real; *forecasts* is text; *ensemble_output_precision* is integer; *reg_use_achievable_target* is Boolean. Removed "Default is ..." duplicates from roles. Fixed missing closing pipe in the *glm_hp_lambdas* row.
- Table 6.2 *Enforce_tied_bounds* changed to lower case *enforce_tied_bounds(false)*; *rand_seed* row renamed to *random_seed* (alias *rand_seed*), as in chapter 13. *forecasts* notes the alias *predictions*.
- Table 6.2 *base_jacobian*: also accepts JCB (the prose already said JCO or JCB).

### ch07
- Table 7.2 *gsa_sobol_samples*: number of runs is samples x (m + 2), where m is the number of adjustable parameters (`Sobol::assemble_runs`: m1, m2, plus one block per parameter). Text said twice the number of samples. Default 4 added to the name.
- Table 7.2 *gsa_sobol_par_dist*: executable (`gsa/main.cpp`) defaults to uniform; invalid values raise an error. Default "unif" added. See question below.
- Table 7.1 *gsa_morris_delta*: default formula corrected to p/[2(p-1)] (was written as p/2[(p-1)]) and multiple condition to 1/[2(p-1)].
- Table 7.2: added *enforce_tied_bounds* (used by `GsaAbstractBase`, applies to both methods).
- Suggested values list and 7.4 table: `morris_p`, `morris_delta`, `morris_r`, `morris_obs_sen` changed to `gsa_morris_*`.
- 7.4 table: fixed `case.sobol.si,csv`, capital "Case." names.
- 7.1.1 note on zero weights: added that only non-zero weighted observations contribute (code message in `gsa/main.cpp`).
- "previous chapter" changed to "chapter 6".

## Removed (not in code)

- ch05: no option removed.
- ch06 Table 6.2 and text: no option removed. The deprecated super-parameter keywords stay in the 6.1 prose, which already says they are ignored.
- ch06 6.3.3: removed the sentence "the number of control variables may change with time. Refer to the PEST++ web site". It was filler.

## Questions for the owner

- ch06 *iteration_summary*: the registry comment says the option is deprecated and "the summaries are always written", and the parser prints a message to that effect. But `OutputFileWriter.cpp` still skips `prepare_iteration_summary_files`, `write_sen_iter` and `write_jco_run_id` when the flag is false. I left the manual saying `false` suppresses ipar/iobj/isen/rid. Which is intended?
- ch07 *rand_seed*: `gsa/main.cpp` reads `RAND_SEED` directly from the argument map, so `random_seed` may not be recognised by PESTPP-SEN. Kept `rand_seed` in Tables 7.1 and 7.2 (chapters 6 and 13 use `random_seed`).
- ch07 *gsa_sobol_par_dist*: registry default is "norm", but `gsa/main.cpp` uses uniform when the option is absent. I documented "unif". Which is intended? The registry default also lacks a "unif" value check.
- ch07 *gsa_morris_pooled_obs*: the registry default is false, but `gsa/main.cpp` starts with true and only ever sets it to true, so supplying false has no effect. It controls `case.mos` (pooled observation sensitivity, grouped through an optional `case.pgp` file). Neither the option nor the files are in the manual. Should they be documented, or the option fixed?
- ch07 *gsa_morris_delta*: registry default is 0.6666, executable computes p/[2(p-1)] when the option is absent. Documented the formula.
- ch05 5.3.5.14: the recommendation to set *panther_master_timeout_milliseconds* to 1000 or more when *panther_persistent_workers* is false cannot be verified in the code. Left in.
- ch05 5.3.5.17 *panther_ping_interval_secs*: the effective ping interval is `min(120, max(value, agent run time))` (`RunManagerPanther::ping`), so values above 120 s have no effect. The text says only that the variable sets the interval. Left unchanged.
- ch05 5.3.5.21 and 5.3.5.22: "Only used when preemption is active" is not checked against the agent code.
- ch06 Table 6.1: *case.parb* "Same as case.bpa" and *case.rid*/*case.fpr* descriptions were not checked against the output writer.
- ch06 *glm_normal_form*: an unrecognised value is silently ignored by the parser (default "diag" stays). Should it raise an error?
- ch06 6.2.1: equation numbers jump from 6.7 to 6.9 (no equation 6.8). Equations were not renumbered because later cross-references use the current numbers.
- ch05 5.3.5.18 *condor_submit_file*: registry group is "general", but only `pest++.cpp` (PESTPP-GLM) reads it. Text already says GLM only.

## Not added (parsed but unused, or debug/test hooks)

- `panther_debug_loop`, `glm_debug_der_fail`, `glm_debug_lamb_fail`, `glm_debug_real_fail`, `glm_debug_high_2nd_iter_phi`, `debug_parse_only` (alias `parse_only`), `debug_check_par_en_consistency`: debug/test hooks.
- `upgrade_augment`, `upgrade_bounds`, `auto_norm`, `mat_inv`: deprecated, parsed and ignored with a message.
- `n_iter_base`, `n_iter_super`, `max_n_super`, `super_eigthresh` (alias `super_eigthres`), `super_relparmax`, `max_super_frz_iter`, `glm_rebase_super`: deprecated and ignored; already described in section 6.1.
- `obscov`, `save_dense`, `check_tplins`, `fill_tpl_zeros`, `tpl_force_decimal`, `additional_ins_delimiters`, `forgive_unknown_args`, `par_sigma_range` (GLM only, already listed): registry group "general" but not specific to chapters 5 to 7 (`obscov` and `save_dense` are used by the ensemble and optimisation tools, not PESTPP-GLM). They belong in section 4.17 or the relevant tool chapter.

## Other observations

- ch05 section 5.3.5.1 and the heading list: sections 5.5 and 5.6 have anchors `s9-4-3` and `s9-4-4` (nested under 5.4 in the anchor scheme). Proposed rename to `s9-5` and `s9-6`.
- ch06 anchors: `s10-1b`, `s10-1-1` ... `s10-1-13` are offset from the section numbers (6.2.x). Heading 6.2.3.1 is at level 3 ("###") under 6.2.3; propose level 4.
- ch06 6.2.1: "Gauss Levenburg Marquardt" corrected to "Levenberg" in prose; 6.2.3.1 uses "Gauss-Marquardt-Levenberg". Consider making the spelling consistent.
- ch06 6.2.5: the sentence in 6.2.5 "By adding equation 6.10 to 6.11" is unusual wording for a mathematical step, left unchanged.
- ch05 5.3.5.23: the long text on host quarantine is correct against `RunManagerPanther.cpp` (z threshold 3.5, QUARANTINED state), but it is long compared with other options.
- ch07 section 7.4: `case.mos` (pooled observation sensitivities, written by PESTPP-SEN in Morris mode) is not in the file table.
- ch07 7.2.1: the objective function is referenced as "equation 3.3", which exists in chapter 3.
