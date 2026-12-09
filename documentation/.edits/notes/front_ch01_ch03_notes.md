# Notes: front (Preface only), ch01, ch03

## Changed to match the code
- ch01 1.2: compiler requirement changed from "C++11 or greater (gcc 4.9 or greater)" to C++17 (CMakeLists.txt: CMAKE_CXX_STANDARD 17, required); CMake 3.15 added (cmake_minimum_required).
- ch01 1.2: Fortran compiler is needed only for PESTPP-PSO and is enabled with the CMake option ENABLE_Fortran (CMakeLists.txt).
- ch03 3.2.1: log-transform restriction now lists initial value, lower bound and upper bound <= 0 (Pest.cpp check_inputs, lines 178-195).
- ch03 3.3.1: "differential evolution process supported by PESTPP-GLM" changed to the evolutionary algorithms of PESTPP-MOU (DE was removed from PESTPP-GLM; see section 6.1).
- ch03 3.3.2: forward increment is subtracted when adding it would exceed the upper bound, not only when the value is at the bound (Jacobian_1to1.cpp forward_diff_1to1).
- ch03 3.3.3: INCTYP "rel_to_max" description removed; Jacobian::derivative_inc handles only "absolute" and "relative". DERINCLB text limited to "relative".
- ch03 3.3.2, 3.3.4, 3.3.5: "best_fit" DERMTHD method removed; Jacobian.cpp uses a parabola only for "parabolic" and the outside points for any other value. "Three methods" changed to "two".
- ch03 3.3.4: FORCEN "switch" now mentions NOPTSWITCH (SVDSolver.cpp line 356: iteration number + 1 > NOPTSWITCH and reduction < PHIREDSWH).
- ch03 3.2.5: equations 3.1 and 3.2 had no numbers (text already cites "equation 3.1" and "equation 3.2"). Added display lines and numbers, and the missing "<= r" in the relative-change expression.
- ch03 3.2.2, 3.2.3, 3.4: *tie_by_group()*, *par_sigma_range()*, *base_jacobian()* written without parentheses (prose rule).

## Removed (not in code)
- ch03 3.3.3: INCTYP "rel_to_max" (two sentences).
- ch03 3.3.2 / 3.3.5: "best_fit" derivative method (the least-squares line description and the "best-fit may be more accurate" sentence).
- ch03 3.3.4: "best_fit" as valid DERMTHD value.
- front Preface: "the water is fine, jump in!" and "state-of-the-art/advanced" wording (style, not code).

## Questions for the owner
- ch03 3.3.3: "rel_to_max" makes derivative_inc return an increment of 0, so the derivative fails. Should the code reject it or implement it? The text now lists only absolute and relative.
- ch03 3.3.4: "best_fit" and "outside_pts" are both parsed without validation. Any DERMTHD other than "parabolic" gives the outside points method. Is "best_fit" meant to be implemented?
- ch03 3.2.5 FACORIG: text says the replacement applies only if the parameter "will increase". Pest::enforce_par_limits applies it to untransformed parameters whatever the direction of change (it also applies it to the last value). Text left unchanged; confirm intended wording.
- ch03 3.2.5: the final paragraph on *random_seed* and PESTPP-MOU shuffling reads like a release note and does not concern parameter change limits. Move it to the *random_seed* entry (chapter 4 or 5) or to the MOU chapter? Only tense changed.
- ch03 3.4: "see appendix 3.5" has no target (section 3.5 is the objective function; the manual has no appendices). The JCO format is described in the PEST manual. Reference left unchanged.
- ch03 3.4: "NOPTMAX to -1 or -2" for filling a Jacobian only. I could not find handling of negative NOPTMAX for PESTPP-GLM in SVDSolver.cpp or the GLM driver (-2 is used in SQP and ensemble tools). Left unchanged.
- ch03 3.4: "PESTPP-GLM and PESTPP-OPT record case.jco": confirmed for OPT (write_jco "jco"); GLM not checked in detail.
- ch03 3.5 last sentence: "do not support covariance matrices in formulation of an objective function". *obscov* is a general option used by ensemble methods and linear analysis. Statement may be outdated; left unchanged.
- ch03 3.3.2: Jacobian.cpp (non-1to1) does not exclude "always_2" groups after the switch, while Jacobian_1to1.cpp does. Text follows the 1to1 behaviour.
- ch01 1.2: minimum gcc version removed because it could not be verified.

## Not added (parsed but unused, or debug/test hooks)
- glm_debug_der_fail, glm_debug_lamb_fail, glm_debug_real_fail (debug hooks; not in these chapters).
- SPLITSWH / split-threshold derivative variables (SPLITTHRESH, SPLITRELDIFF) are implemented in Jacobian.cpp but not described in ch03; check whether chapter 4 documents them.

## Other observations
- ch01 Table 1.1 does not list PESTPP-APPL (section 5.6 describes it as a utility, not a PEST++ analysis tool), so it was left out.
- ch01: caption format changed to "Table 1.1." and in-text "table 1.1" to "Table 1.1".
- ch03 uses "optimization" and similar; spelling to be converted by script.
- ch03 3.1: "As described in the following chapter" in 3.2.2 correctly points to chapter 4.
- Preface says "version 15 of PEST" and cites White et al 2016; not verifiable from the code.
- Title block shows "Version 6.0.0a5"; not touched.
