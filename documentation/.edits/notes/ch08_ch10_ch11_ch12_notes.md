# Notes: ch08 (PESTPP-OPT), ch10 (PESTPP-SWP), ch11 (PESTPP-PSO), ch12 (PESTPP-DA)

## Changed to match the code

- ch08 *opt_coin_log*: text and Table 8.2 said integer 1 to 4 (verbosity). The option is Boolean, default true. It also controls writing `case.N.mps` files (sequential_lp.cpp). Section 8.2.10 and the table were rewritten.
- ch08 Table 8.1: `case.N.sim+fosm.rei` and `case.N.est+fosm.rei` are written as `case.N.sim+chance.rei` and `case.N.est+chance.rei` (Constraints::write_res_file). Also "A residuals value" changed to "A residuals file".
- ch08 Table 8.1: added rows `case.N.jcb` (response matrix), `case.N.jcb+chance.rei`, `case.slp.iobj.csv` and `case.N.mps`, which the code writes but the table omitted.
- ch08 section 8.2.9 and Table 8.2: *opt_recalc_fosm_every* in prose changed to *opt_recalc_chance_every*, as used in the table and chapter 13. Both names are accepted (alias). Alias noted in the table row.
- ch08 Table 8.2: added *opt_chance_schedule()* (group opt; read by Constraints::initialize_chance_schedule and used by the SLP loop through should_update_chance).
- ch08 Table 8.2: *rand_seed* changed to *random_seed* (registry primary name; *rand_seed* is the alias), to match chapters 13 and 14.
- ch08 Table 8.2: type words "string"/"boolean" changed to text/Boolean. "Default is ..." removed from role text where the default is already in the name.
- ch10 *sweep_chunk*: type changed from text to integer.
- ch10: removed the *ies_csv_by_reals* bullet and table row (see Removed).
- ch10 text said the output file extension may be JCO/JCB; the code (prep_sweep_output_file) writes CSV or BIN only. Text corrected.
- ch10: prose names *sweep_parameter file()* and *sweep_output_file()* changed to the registry primary names *sweep_parameter_csv_file* and *sweep_output_csv_file*.
- ch10 *sweep_parameter_csv_file* row: extension list now covers csv, jcb, jco and bin (sweep.cpp). Any other extension is an error.
- ch10 *sweep_output_csv_file* row: a .bin extension selects dense binary, anything else is CSV.
- ch10: *Sweep_include_regul_phi* corrected to lower case with default (false) in the name.
- ch11 Pareto-mode specs file (Figure 11.3): readpso reads extra lines that the figure omitted: NGRID (REPMODE 1) or LONORM (REPMODE 2) after the NREP line, then SUPREP NITEROUT, then NITEROUT lines of ITEROUT. Figure 11.4 already contains them (`0` and `2 -1`). Added to Figure 11.3 and described in a new paragraph after REPMODE.
- ch11 NOBJGP in pareto mode: "should always be set to 2" contradicts the composite-objective text (PTOGPNME/PTOW) and readpso (only the number of Pareto groups is fixed at 2; NOBJGP is the number of objective groups). Reworded.
- ch11 external initial-swarm file: text required the number of positions to equal NPOP. The code (readpso, estimation.f90, pareto.f90) reads the count from the first line and generates the remaining particles randomly if it is smaller. Text and Figure 11.5 label (NPOP changed to NITP) updated.
- ch11 `case_x.rep` files: the code writes `case_xxxx.rep` (four-digit iteration number, `I4.4`), for iteration 0 and for the iterations selected by NITEROUT, not for every iteration. Table row updated.
- ch11: NFORGIVE changed to NFORG, PTGPNME to PTOGPNME, NPTOGP reference removed (not a spec-file variable). "Preto" changed to "Pareto".
- ch11: equation labels `(X.3)` and `(X.4)` changed to `(11.3)` and `(11.4)`. Two references to velocity equation given as "Equation 11.1" (C1/C2 and IINERT/FINERT/INITER) changed to equation 11.3. Table caption "Table X.1" changed to "Table 11.1." and moved below the table.
- ch11: "with the following command" removed from the sentence on starting agents. No command follows it in the text.
- ch12 string cycle example: “3:16” described as "4th to 15th cycle". The stop value is inclusive (cycle_in_range in Pest.cpp), so 4th to 15th is “3:14”. Text changed to “3:14”. The other examples are consistent with an inclusive stop.
- ch12 Table 12.1: global per-cycle ensembles `case.global.<cycle>.pe/oe` are written as csv only (DaCycleDriver::end_cycle); the jcb rows and the *save_binary* statement were removed for them. The "global obs+noise" file is written once as `case.global.obs+noise.csv/.jcb` (not per cycle), so the row was changed. Typos fixed in `case.gobal...` and `Case.global...pcs.csv`.
- ch12 section 12.2.3: "par_state_link" corrected to "state_par_link" (the column name in the code).
- ch12 Table 12.2: *da_noptmax_schedule* row now states that values must be -1 or greater than zero and that NOPTMAX in the control file must not be zero when the file is supplied (DataAssimilator::initialize_noptmax_schedule). *da_hotstart_cycle* default (0) added to the name. *da_stop_cycle* now says processing stops after that cycle. Type words normalised (bool, string changed to Boolean, text); names lower-cased.
- ch12 section 12.3.2: "every single one!" claim reduced to "all PESTPP-IES arguments are accepted". See the question on *ies_include_base*.

## Removed (not in code)

- ch10 *ies_csv_by_reals* (bullet in section 10.2 and Table 10.1 row): the sweep reader (prepare_parameter_csv in sweep.cpp) never reads it. Rows are always realisations in a sweep CSV.
- ch10 *ensemble_output_precision* (Table 10.1 row): not used by PESTPP-SWP. The sweep CSV is written with a fixed precision (std::numeric_limits<double>::digits10).

## Questions for the owner

- ch08 *opt_chance_schedule*: the file is indexed by SLP iteration (the code calls `should_update_chance(slp_iter-1)` in some places and `slp_iter` in others). I described it as "iteration numbers"; please confirm whether the numbering starts at 0 or 1 for users.
- ch11 REPMODE: text says only 2 (loneliness) can be used and the adaptive grid is "under development". The code fully reads and implements REPMODE 1 (NGRID, grid fitness, hypercube output). I kept the text and documented NGRID as "read only if REPMODE is 1". Should the statement be removed?
- ch11 NITEROUT = 0: the code evaluates `iterout(iptout)` even when NITEROUT is 0, which looks undefined. I did not document the NITEROUT = 0 behaviour.
- ch11 estimation mode "parunc" (PESTMODE parunc): readpso/parunc.f90 implement a third mode (spec-file line NREAL THRESH INERTHR SDIM NOPSO, optional Jacobian file, output `case.pun`). Not documented in the chapter and not added; please decide whether to document it.
- ch11 VMAX: chapter says it "must range from greater than zero to one"; the code does not check this. Left unchanged.
- ch11 text at the start of 11.1 says "the Differential Evolution (DE) method discussed previously in this document". DE is described in chapter 13 (MOU), which comes later. Left unchanged; please confirm wording.
- ch12 section 12.2.2.1 says the batch default gives parameters cycle -1 and observations cycle 0, section 12.2.6 says everything is in cycle 0. Which is correct?
- ch12 *ies_include_base*: DaCycleDriver::initialize forces *ies_include_base* to false for the global ensembles (the base realisation is handled per cycle). Is "all PESTPP-IES arguments are supported" still accurate, and should *ies_include_base* be mentioned?
- ch12 *da_enforce_bounds* (section 12.2.3) works only through the "da_" to "ies_" mapping to *ies_enforce_bounds*. Kept; please confirm it should be left as an unlisted DA alias.
- ch12 `case.<cycle>.<iter>.par`, `.obs`, `.base.par` and `.base.rei` rows were not re-verified file by file against the writer code.
- ch12 section 12.2.4: the cycle tables must have cycle -1 in the control file for table-listed items; this was not re-checked against process_da_*_cycle_table.

## Not added (parsed but unused, or debug/test hooks)

- *opt_use_robust* (opt group): PESTPP-OPT stops with an error if it is set (sequential_lp.cpp). It is a PESTPP-MOU/SQP option.
- *opt_chance_points* (opt group): only read by MOU/SQP. PESTPP-OPT does not use it.
- *sweep_base_run*: PESTPP-SWP throws "base runs no longer supported by sweep" if it is true.
- *save_dense* resets the sweep output file to `sweep_output.bin` when *sweep_output_csv_file* is not passed. It is a general option; not added to Table 10.1.

## Other observations

- ch12 contains unresolved placeholders: "(See Figure\*\*\*)" and "Fig \*\*\*" in section 12.2.2, "(ref)" in 12.2.2, "(see \*\*)" and "(see\*\*\*)" in the steps list (12.2.5), "\[add a figure that shows this table\]" in 12.2.4, and "TODO: Add use case table images here" in 12.3.1. None could be resolved without the figures. Please supply them or delete.
- ch12 section 12.2.6 refers to "section 5" and now reads "chapter 5". Chapter 5 anchor and numbering are unchanged.
- ch12 heading numbers do not follow the anchors (`s15-2-3` is "12.2.2.1"). Not changed.
- ch11 section 11.2.3 has a bold sub-heading "PESTPP-PSO" (swarm initialisation) that is out of place; I propose "Initial swarm" or similar. Not changed. Other bold sub-headings in 11.1 ("Publications", "Basic") are also non-numbered.
- ch11 does not state that PESTMODE in the PEST control file selects estimation or pareto; the code reads it in readpst. It is shown in Figure 11.1 only.
- ch08 section 8.1.2 and 8.2 prose were not reworded beyond the fixes listed above, to keep the diff small. Headings and equation numbers in chapter 8 are unchanged, as chapters 13 and 14 refer to them.
- ch08 `case.N.par_stack.csv` and `case.N.obs_stack.csv` rows: the code writes `case.N.par_stack` and `case.N.obs_stack` with a csv or jcb extension. Left unchanged.
- ch10: the intro says PESTPP-SWP reads PESTMODE; not checked against the code.
