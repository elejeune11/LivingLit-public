## Record reader

- **Cell source.** Methods describe HES2 hESC (by reference to [3]) and, "for select experiments", ThermoFisher iPSC. No experiment says which it used. Cell line, differentiation, hiPSC medium and coating, confluency, dissociation reagent and purity method are *not stated* with a note; the iPSC protocol's printed details (CHIR 99021, IWP2, tankyrase inhibitor, mTeSR1, PLO-laminin, Synthemax, TrypLE, 22–26 hours) and the HES2 ones (MEF, Matrigel, Collagenase, hypoxia) are therefore not in any context. The schema has no "one of two, unknown which".
- **CCD model terms** (percentage of cardiomyocytes; collagen squared) are written as omnibus items over all 15 conditions: the schema has no form for a regression term, and a main effect would need sides the paper does not print.
- **Predicted optimum** (90% CM, 2.03 mg/mL, 75,400 cells) and the response surfaces (Supplementary Fig. 7B) are model outputs: left out. Claims C02, C13 and C32 rest on the CCD items only. Mold stress (Supplementary Fig. 2) and the well volumes and areas (Supplementary Fig. 1C) are also left out.
- **Tests.** Mann-Whitney is stated for "the drug screen experiment" (applied to F4). ANOVA with Tukey is stated for "statistical analyses between groups"; attaching it to S6C, S8 and F6C is my reading.
- **F2 n.** Legend: three experiments of three replicates. Methods: 64 runs with four replicates (eight at the centre). Labelled, not corrected.
- **F4/F5.** The legend prints doses as "nm"/"µm", the axis as nM/µM; the axis wording is used, and the context quotes match it only because case is ignored. Doses 0.01 and 0.1 µM in F5 are figure text (kind: unit). F5 spread is the median absolute deviation, absent from the spread list. The F5 vehicle is not described; its treatment is `none`. F4 drug groups do not list DMSO because the paper says only that the vehicle control contains it.
- **Pacing `none` in F4 and F5DE** rests on the Discussion ("a lack of mature pacemaker cells or external electrical stimulation during our assay"), which is hedged ("may result from").
- **Axis-starred pairs only.** Doses without an asterisk in F4 are in the dose-series item, not written as n.s. pairs. The S8 pairs are written because the text says there were no significant effects relative to control.
- **S8.** Formulation, stimulation protocol and frequency are not stated. Five of seven growth factor names are printed only on the figure axis (kind: unit). HRG's expansion ("Histidine-glyco-protein") is labelled as a suspected error.
- **S9D.** Centrifugation speed has no field: `other_conditions`. Collagen 2.2 mg/mL is given to F5DE only; whether S9D, S9E and F5C used it is not stated. Whether S9D was measured by the automated method is not stated.
- **F6 "~2-fold higher than the associated controls"** does not name the pair: the value is `over` [epi9, control, cfb9]. For the epicardial groups, cell types include cFB because the base formulation does (an inference through "our optimized base CaMiRi formulation"); that value carries its own anchor, whose quote does not hold every word of the wording. cell_types and composition differ together, so pairs with the control are confounded by construction. The total cell number after adding a fraction is not stated. The 33% failure is printed for "the 33% condition" (text) and for the epicardial fraction (legend); the item names both groups.
- **Printed inconsistencies with no item to hold them:** mastermix incubation 15 min (Methods), 20 min (Supplementary Figs 3, 4), 30 min (automated); medium 300 µL (Methods), 200 µL (Supplementary Figs 3, 4); CaMiRi "within 24 hours" (Fig. 1) and "1–3 days" (Methods).
- **F1DE** is the device without cells: its context is *not applicable* in the unit, so positive defaults are repeated in every cell unit and not in `default_context`.
- **Cross-reference.** The text cites contraction frequency for Supplementary Fig. 7, which plots post deflection.

## Figures and data reader

- **S8 (Supplementary Fig. 8).** Not read: both panels are bars with upward error bars and no individual points (`no_points`). The panel is an image embedded in the supplement .docx; the .docx holds no tables and no embedded workbooks, so no released data give these groups. n per group is not printed beyond the legend's "three experiments with at least two replicates each".

## Vocabulary agent

- **Platform.** CaMiRi is placed under *ring-shaped engineered tissue* (a closed ring cast in an annular reservoir), although its two flexible cantilevers also fit *tissue between two pillars*. One parent only, so platform@1 matches neither better.
- **Pluronic.** "5% Pluronic Acid" is a pre-treatment of the empty wells, not a coating for replated cells; no other field holds it. Grade not stated, so a new own term without CHEBI:233003 (Pluronic F-127).
- **HRG.** Printed as "Histidine-glyco-protein"; the reader suspects heregulin. Mapped to an own term with identity unclear, not to neuregulin-1 or CHEBI:231555. No HRG synonym, so another paper's HRG does not match it.
- **GLP-1.** ChEBI has both CHEBI:749689 (glp-1) and CHEBI:80270 (Glucagon-like peptide 1); the exact label was used.
- **G-CSF.** Not in ChEBI under that name (filgrastim is a named drug); own term, as for GM-CSF.
- **Pacing "stimulation" (S8).** Maximum capture rate implies electrical stimulation, but the stated value does not say so: *pacing, stimulus not stated*.
- **Relative force / relative beating frequency.** `expressed_as: fold` because the control bars are 1 (Figs 4, 5D, 5E, 6C); no unit or word prints it. *normalised* was the alternative. "Relative change in contraction amplitude" is the Fig. 4 definition, but the bars are ratios.
- **Formation and remodeling time** share one measure term. The criteria differ (24 hours, 1–3 days, 7 days), so `criterion` is left out and the values could meet only as conditional.
- **Contraction amplitude (S9D, F5C)** is matched by code to *contraction amplitude, readout not fixed*, though Fig. 5 prints it in µm of post deflection (*post deflection* would fit F5C). The record's wording could say so.
- **F5C and F1E values.** b and r2 are fit results, not values of contraction amplitude or of the post spring constant; the record gives them the measure's term.
- **Record values to check.** F6C_fail names cfb33 although the legend gives only the epicardial fraction (already in the reader's log). Pacing `none` in F4 and F5DE rests on a hedged sentence, and code treats it as known.
- **Flags and split requests:** none.

## Formula agent

- **Supplementary pictures not seen.** Extracting the .docx images needed approval that was not given. The beam equation (Supplementary Fig. 1D) is taken from the record's definition of F1E_slope. The cantilever's L and r (Supplementary Fig. 1A) are written `not_stated` with a note: the schema has no form for "not looked at". E is not a number in the text or the record. The beam's assumptions are *not stated* in the text and legends only.
- **Beam against measured slope.** No output is given for the beam step: the printed slope 5.6946 is the measured curve. "Confirmed empirically" cannot be checked without L, r and E.
- **Force step.** The paper never says which curve (measured or theoretical) gave the forces, nor what "total" force sums. F = k*x is attached to F4A, F4B, F4C and F6C as my reading of "standard curve for force measurements"; x is not printed. Fig. 4 may skip force altogether: its legend plots contraction amplitude. F2A prints the deflection itself.
- **Linear spring, reported.** R² = 0.9991 is a fit over about 0 to 220 µm (figure). Small deflection is *not stated*: no cantilever length is available to set a limit.
- **Relative force, Fig. 4.** The legend says "relative change in contraction amplitude", the text "relative to a vehicle control", and the control bar is 1. Written as the ratio; the relative change is a labelled alternative.
- **Relative force, Figs 5D and 6C.** Only the axis title gives the operation: no formula. Fig. 5E has "relative beating frequency" in the text, so it maps to the ratio; its reference (vehicle or own baseline) is an alternative.
- **Medians.** F5 bars are medians; `aggregation` has no such value, so F5E is written *not stated*.
- **"~2-fold higher".** Written as a ratio over an unnamed control; +200 % is an alternative.
- **Line fits** (Figs 1E and 5C) and the quadratic response surface model have no library entry. The first two are `no_formula`; the response surface model is a test, not a derivation.
- **Fig. 5B beats per minute** is f = 1/T from figure text, anchor *not stated*. R² bounds were not listed: R² of a line through the origin need not lie in [0, 1].
- **Library version** 92 is taken from the header of the last entry written, the count of versions in the field's log. Nothing proposed.
- **Process.** A grep over `records/*/derived.yaml` read the `formula_library_version` lines of other papers, and opening 2021_Lauschke's file was attempted and denied. Neither was used here.
