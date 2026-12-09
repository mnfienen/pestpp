## Changed to match the code

- Table 9.4 *ies_subset_size(4)*: default is -10 (10 % of the ensemble), per pest_data_structs.cpp. Role reworded ("percentage" kept).
- Table 9.4 *ies_use_prior_scaling(false)* and section 9.2.4 "default ... false": code default is true. Both changed to true.
- Table 9.4 *ies_bad_phi(1.0E300)* and *ies_bad_phi_sigma(1.0E300)*: code default is the largest double. Changed to 1.8E308.
- Table 9.4 *ies_verbose_level*: type "0, 1 or 2" changed to integer; the code accepts 0 to 3 and resets larger values to 3. Role and section 9.2.8 updated.
- Table 9.4 *ies_enif_shrink(0.001)*: default is -1.0, meaning per-parameter ridge chosen by cross-validation (k/(N-1) if fewer than 20 realizations). Row and section 9.2.12 text updated.
- Table 9.4 *ies_enif_h_lasso*: also active without a graph (a value > 0 selects the lasso H on the covariance path). Role updated.
- Table 9.4 *ies_enif_ridge*: used only when no graph is supplied and *ies_enif_h_lasso* is zero. Role updated.
- Table 9.4 *ies_use_enif*: prior can also come from *ies_enif_prec_file*.
- Table 9.4 *ies_multimodal_alpha*: role said "Default is 1.0 (disable)" but the default is 0.0 and 0.0 disables; code errors only if > 1.0. Role rewritten.
- Table 9.4 *ies_pdc_sigma_distance*: default is -1.0; a non-positive value uses range overlap instead of a standard-deviation test. Role updated.
- Table 9.4 *ies_enforce_chglim*: only applied inside the *ies_enforce_bounds* branch. Role updated.
- Table 9.4 *ies_upgrades_in_memory*: "only activated if npar > 100K" reworded to match code (set to false only if not supplied and npar > 100,000).
- Table 9.4 *ies_mda_dec_fac*: described as "final" factor; code multiplies the previous factor by it each iteration. Role changed.
- Table 9.4 *ies_n_iter_reinflate*, *ies_reinflate_factor*, *ies_reinflate_solver*, *save_dense*, *ies_use_phi_lambda_iters*: defaults added or corrected. *ies_reinflate_solver* default is an empty list, so shown as `()`.
- Table 9.4 *save_dense*: "save_binary" corrected to *ies_save_binary*.
- Section 9.2.3: negative *ies_reg_factor* with *ies_use_approx(true)*. The code resets *ies_use_approx* to false with a warning (EnsembleMethod, "negative reg_factor passed, implying a full solution"). Text rewritten. The text also cited "equation 19" for the full solution; equation 18 is the one with the prior term (as stated earlier in the section), so changed to 18.
- Section 9.2.5 Figure 9.2 control file: *ies_lambda_scale_fac* is not an option; changed to *lambda_scale_fac*.
- Section 9.1.16/9.2.12: prior precision is estimated from the prior ensemble unless *ies_enif_current_prec* is true. Sentence qualified.
- Added *ies_enif_prec_file*, *ies_enif_current_prec*, *ies_enif_save_h* (Table 9.4 rows and a paragraph each in section 9.2.12). Facts from EnsembleSolver::init_enif_graph, solve_enif, EnifGraph::load_precision: the precision file must be square, symmetric, positive definite over the adjustable parameters; it overrides *ies_enif_graph* and its pattern is the graph; *ies_enif_current_prec* needs *ies_use_approx* true (error otherwise) and is ignored with a precision file; *case.N.enif_H.jcb* is written only when a sparse H is estimated and not by the multimodal EnIF solve.
- Table type words normalised (double, int, bool, string, Text, Real, lists) to real, integer, Boolean, text. Defaults moved into parentheses after names; "Default is ..." sentences removed from roles. Captions of Tables 9.2 to 9.4 now "Table N.M. ..." and the section 9.4 intro matches the style guide.

## Removed (not in code)

- *ies_lambda_scale_fac* in the Figure 9.2 control-file listing (replaced by *lambda_scale_fac*, see above).

## Questions for the owner

- Section 9.2.4 says prior scaling helps for very large problems (> 300,000 parameters) and "is not so effective" for fewer, yet the code default is true. Keep the advice, or change the default?
- *ies_weight_ensemble* role says it is "only used with *ies_multimodal_alpha*" (also section 9.1.14). The code uses the weight ensemble in phi calculations for all solvers and warns it is "highly experimental". Is the restriction still intended?
- *ies_verbose_level* 3: code adds extra output above level 2 but I did not trace what. Describe it?
- *ies_num_threads* default -1: meaning (single thread?) not stated in the manual. Not changed.
- Section 9.2.3: confirm that a negative *ies_reg_factor* scales the prior term of equation 18 (code comment says the upgrade uses |ies_reg_factor|).
- *obscov* row says the file may be a ".unc" file; I could not verify this for the observation covariance.
- Section 9.1.6 does not mention that *ies_no_noise* errors with *obscov* or *ies_observation_ensemble*, nor that *ies_drop_conflicts* errors with *obscov*. Add?

## Not added (parsed but unused, or debug/test hooks)

- *ies_debug_fail_subset*, *ies_debug_fail_remainder*, *ies_debug_bad_phi*, *ies_debug_upgrade_only*, *ies_debug_high_subset_phi*, *ies_debug_high_upgrade_phi* (debug hooks).
- *ies_localizer* related deprecated values (“covariance”, “observations”) are already documented as deprecated.

## Other observations

- Figure numbers are duplicated: Figure 9.1 (localization matrix and multimodal), Figure 9.2 (control file and weight ensemble). "This is depicted on Figure 9.1" (section 9.1.14) and "From figure 9.1, the initial value ..." (section 9.2.5) are ambiguous. I did not renumber; proposed numbering would need all figures in the chapter renumbered.
- There is no Table 9.1; tables start at 9.2.
- Heading anchors use `s13` ids although the chapter is 9 (not changed).
- Section 9.1.2 says PESTPP-IES uses "the weights ... as inverse of standard deviation" and later notes automatic no-noise default since 5.2.10; consistent with code, not rechecked line by line.
- Prose in sections 9.1.1 to 9.1.15 and 9.2.1 to 9.2.2 contains wording issues (typos such as "I advance", "relizations", "ration", "Levenburg", chatty phrases like "isn't that nice!", "But fear not") that I left unchanged to keep the redline small, beyond option-related fixes. A language pass is still needed.
- Registry coverage: all 77 *ies* options other than the six *ies_debug_* hooks are now in Table 9.4. General options checked: *parcov*, *obscov*, *par_sigma_range*, *tie_by_group*, *enforce_tied_bounds*, *rand_seed*, *ensemble_output_precision*, *save_dense*, *lambda_scale_fac*, *max_run_fail*.
