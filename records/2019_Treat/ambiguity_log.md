## Record reader

- **A context set whose members are stated in separate sentences cannot be anchored.** `differentiation_factors`
  is "CHIR99021 + IWP2 + KY0211": the three molecules are named in three sentences of Methods 2.1, so no ≤30-word
  quote holds the whole set, and `context_anchors` requires one quote that holds every word of the value. I used the
  `ContextObj.anchor` escape (a value that carries its own anchor is exempt from `context_anchors`) and anchored it to
  the Wnt-activator sentence, with a note. The spec has no rule for a set spanning sentences; a per-member anchor list
  would fit it better.
- **A unit may not override a field that `default_context` holds** (code rule), but an evidence item may. Fig. 8B is a
  heterologous experiment (TSA201 cells transfected with WT hERG ± MirP1), so almost the whole hiPSC-CM culture context
  is wrong for it. It is not a native-tissue or other-study group, so the benchmark escape does not apply and the group
  `kind` must not be bent to get inheritance dropped. I put the eighteen overrides in the item's own `context`. A
  "different system, inherits nothing" unit kind would be the honest construct.
- **`insulin_day` is written as "day 8"** from "kept in RPMI1640/B27 (+insulin) for days 8–10". The paper never words it
  as a day of addition; I took the first day of the stated window rather than leaving the field *not stated*. Flagged
  here because it is one step away from the forbidden "computed from protocol durations".
- **`supplements` was limited to "triiodothyronine + dexamethasone"**, with B27 (+insulin) treated as part of
  `cm_medium` ("RPMI1640/B27") and 50 µg/ml L-ascorbic acid left out because the paper states it only for the
  differentiation basal medium. "Sets are complete per group" and the one-anchor rule pull in opposite directions here.
- **Cd2+ recorded as a `treatment`.** 300 µM CdCl2 is in the bath of every voltage-clamp recording to block ICaL. It is
  in both groups' treatment sets of F2, F4, F5, F6 and TXT1, so code sees E-4031 / NS3623 as the single varying factor.
  It could equally be a `measurement_medium` qualifier.
- **Which preparation the E-4031 action potentials came from.** Methods 2.4 says APs were recorded "using either high
  resistance microelectrodes or whole cell patch pipettes". Fig. 1B says "using a patch electrode", Fig. 7 says "high
  resistance electrodes" on monolayers. I therefore gave T1/F1B `preparation: dissociated single cells` in HEPES buffer
  and T2 `spontaneously beating monolayer` in HEPES-Tyrode's. The paper does not state this split for Table 1.
- **"significant" with no printed P.** F2_IKr_E4031 and F4_IKr state a significant effect but print no P and no
  asterisk. I wrote `p: "p < 0.05 (Methods)"` on the Methods' paper-wide threshold, as the brief directs for asterisks;
  the brief does not say whether a bare word "significant" counts the same way.
- **Table rows with no asterisk** got `p: "not stated"`, not "n.s.": the table marks only what is significant.
- **The control MDP is printed twice.** Results text: "–68.1 ± 3.9 mV (n = 7, N = 3)"; Table 1: "-68.9 ± 3.9 mV
  (n = 7, N = 2)". Both are in T1_MDP as `mdp_ctrl_table` / `mdp_ctrl_text` with a suspected error. The `Value` model
  has no anchor, so the text wording is quoted only in the `why` of the suspected error, not anchored.
- **Fig. 2C and Fig. 6C each carry two n.** Fig. 2C: text n = 17, N = 4 vs legend n = 7, N = 3; Fig. 6C: text
  n = 6, N = 2 vs legend n = 7, N = 3. Recorded as suspected errors; I used the text's n in `n.printed` in both cases
  because the text's n sits with the printed values. `N` is never defined in the paper (differentiations, probably);
  `n.counts` says so.
- **Fig. 9 has no numbers at all** — six mRNA items with `n = 3, N = 2` and no values. Left for the figures reader.
- **Fig. 9's day contradicts the paper-wide day.** "All experiments were performed on hiPSC-CMs 30 days
  post-differentiation", but RNA was isolated "15 days after plating" from cells dissociated "around day 25". I wrote
  the stated wording per unit and noted the conflict rather than calling either an error.
- **No record-level `other_conditions`.** "passage 18–25" for the hiPSCs holds for the whole paper and no field takes
  it, but `other_conditions` sits only on units and groups, so it is not recorded anywhere.
- **Fig. 8C is one group, not a pair.** The panel shows the E-4031-sensitive difference current, i.e. a quantity
  derived between the drug-free and drug recordings. Written as one group with `treatment: E-4031` and a note; a
  derivation would be the better home.
- **c_res_ns_summary and c_res_phase34 assert three directions at once** (hyperpolarization, slowing, APD shortening),
  whose printed directions are not all the same, so `asserts_direction` is left unset rather than split into three
  claims that would duplicate the abstract's three.
- **"We did not observe any effect of pacing rate…" (Discussion 4.1)** is a result that appears nowhere else in the
  paper — no figure, n or test. Recorded as a stated claim with an empty `rests_on`, not as a text unit, because there
  is no measurement to record.

## Vocabulary agent

- **Collagenase II as a term, not a qualifier.** Rule 4 (second dimension → qualifier `type` on *collagenase*) competes with the existing sibling *collagenase type I*, a term. I added *collagenase type II* as a term so the two compare as *differ*, not *broader*, and set a scope on type I.
- **"Cd2+" mapped to cadmium dichloride (CHEBI:35456).** Methods 2.7 says 300 µM CdCl2 was added; legends say Cd2+. No synonym added: the ion (CHEBI:48775) is broader than the salt. Cd2+ is in both groups of F2, F4, F5, F6 and TXT1 (a constant ICaL block); the reader put it in `treatment` and I left it there.
- **"IKr tail current" mapped to current density.** The summary panels' units are not printed in the text; Results 3.1 gives Fig. 2C as a density (pA/pF), so the F2, F4 and F5 tail-current items were taken as densities. "Ito" (TXT1, % of control) is also mapped to current density, `expressed_as: % of baseline`.
- **"'pseudo' T-wave" mapped to field potential waveform morphology** (feature *pseudo T-wave*), not T-wave amplitude, because the paper describes it as flattened *and* prolonged.
- **"HEPES buffer" mapped to HEPES-buffered saline.** The composition (Methods 2.7) is a salt solution, but the term's scope says "named as such"; no synonym added, since "HEPES buffer" may mean HEPES added to a medium elsewhere.
- **"sodium L-lactate purification medium"** is not printed as a phrase (the reader's wording), so no synonym; mapped to *metabolic selection* with substrate, concentration and duration qualifiers.
- **NS3623** is not in ChEBI (searched by code name and chemical name): own term `treatment:ns3623`.
- **New measure** *current during action potential clamp* (F8B, F8C), with a loose standing key that adds `transgene` (heterologous hERG vs native IKr).
- **Flag:** transgene "WT hERG ± MirP1" is *several conditions* (with and without MirP1); the reader should say which Fig. 8B shows.
- **Split requests:** cm_medium "RPMI1640/B27" (B27 → supplements); platform "matrigel coated dishes" (matrigel coated → replating_coating); preparation "spontaneously beating monolayer" (spontaneously beating → pacing).
- **Possible reader slips:** preparation "monolayer" (F1A, F3) reads like a platform; T2 has platform "monolayer" and preparation "spontaneously beating monolayer", which repeats it. F9's day (15 days after plating) conflicts with the paper-wide 30-day statement, as the reader noted.

## Formula agent

- **Current density (F2, F6):** the paper never writes "current divided by capacitance"; it says "density" (F2) or prints only the unit pA/pF (F6). I treated the unit and the word as naming the operation and mapped to `ratio_def` (J = I/Cm). Neither currents nor capacitances are printed, so code can check identity only.
- **Ito in % (TXT1):** "108.9 ± 4.5%" is printed without naming its reference. I took the drug-free recording of the same cell as the denominator ("recorded in absence and presence of NS3623"), as the record's "% of baseline" does. Aggregation (mean of per-cell ratios or ratio of means) is not stated.
- **qPCR (F9):** the methods name the "ΔΔCt relative quantification method" [19], but the figure shows several genes "relative to 18S expression × 100000" with no calibrator sample, which reads as 2^-ΔCt against 18S rather than ΔΔCt. I wrote the method as named (`ddct_relative_expression`) and put the ×100000 display factor in a note, not in the formula, since a constant display factor would otherwise read as a conflict. No values are printed and Fig. 9 has no readings, so there is no output.
- **F8C difference current:** the subtraction's sign (control minus E-4031) is the usual one but is not written. It is mapped to `difference_from_reference` with no output (traces only).
- **Not derived:** the F2/F4/F5 IKr tail current summary panels may also be densities, but no values or units are recorded for them, so I wrote no derivation.
- **Bound:** `fraction_bounds` applied to the EAD count "3/7".
- **Observation for the record reader (not a formula issue):** T1 values named `*_sd` carry `kind: sem`.
