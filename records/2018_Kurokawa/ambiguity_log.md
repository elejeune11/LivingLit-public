## Record reader

- **Dose levels as groups.** The spec says a level of a number inside one experiment is its own group. The
  four dose-response panels (F1, F2A, F2B, F3A) plot 8–11 doses whose values appear only on a log axis
  inside the image, and the paper prints no dose numbers except the single doses used elsewhere (10 μM
  doxorubicin, 1 μM trastuzumab, 1 ng/ml NRG-1, 100 ng/ml HB-EGF) and one threshold ("above 0.1 ng/ml",
  "above 10 μM"). Writing one group per level would mean inventing doses from tick positions, so each curve is
  one group ("Control (doxorubicin dose-response)") and the dose is left to the figures reader's `x`. The
  printed significance along a curve is therefore one item per curve pair, not one per dose.
- **Which test for the dose-response items.** No test is printed beside any dose-response result. The Methods
  state which test is used for which kind of comparison ("two-way ANOVA in conjunction with Dunnett's
  (comparing dose-response to its control) or Holm-Sidak's (comparing dose-response across different
  curves)"), so I wrote the one the Methods assign to that comparison, labelled "(Methods)". The same for
  "one-way ANOVA with Tukey's multiple comparison test (Methods)" on the column panels. This is a reading of
  the Methods, not a printed test beside the panel.
- **n.** Only a paper-wide lower bound is printed ("All experiments were performed using at least 3 biological
  replicates per condition"), while the scatter panels show 6–24 points. I wrote that sentence as every item's
  `n.printed`; the per-group counts are for the figures reader.
- **ECFC-ECs are not an engineered hiPSC group, and not a benchmark kind.** Primary endothelial colony forming
  cell-derived ECs appear as a group in F4A (NRG1 expression) and alone in S2 and TXT1. They are neither
  *native tissue* nor *other study*, so they stay `engineered` and every hiPSC-protocol field is written out
  per group as *not applicable* or *not stated*. That forced those fields (cell_line, differentiation_factors,
  genotype, …) out of `default_context` and into every unit, because code refuses a field that sits in both.
- **"Relative" vs "normalized" LDH release** are two different quantities with two Methods definitions
  (relative to the no-drug control; baseline-subtracted and normalized to the doxorubicin group). I kept the
  paper's two measure wordings apart and gave the normalized items the Methods formula as their `definition`.
- **Percentages that relate groups outside the item's unit.** In F3C the paper compares cardioprotection as
  "56 ± 14% vs. 63 ± 5%", which are decreases against doxorubicin alone — a group that panel does not show. I
  attached them to their own groups with `expressed_as: % change` and `normalised_to: doxorubicin alone`
  rather than to a pair the panel does not print. 56 ± 14% is also printed in F2C, where it is a `between`
  value of that unit's pair; the two are in different units, so they are not written as one duplicated value.
- **Fig. 3A legend self-contradiction** ("a dose-response curve of HB-EGF with or without the presence of
  HB-EGF") is recorded as a `suspected_error` on the item and as a unit note; the text and the key say the
  curves are with or without doxorubicin. Not corrected.
- **Fig. 1B does not exist**; the text cites it for the NRG-1 dose-response, which is Fig. 2B. Written as a
  cross-reference.
- **Figure-only significance.** Several brackets ("n.s." between Dox and Dox+TZM in Figs 2C/3B, "**" between
  Dox+HB-EGF and Dox+NRG-1+HB-EGF in Fig. 3C, "n.s." between iPSC and iPS-CM in Fig. 4A) have no sentence.
  They are items anchored `kind: unit` to their bracket. Where the text also gives a P for the same pair
  (p = 0.69, p = 0.63, p = 0.55), the text P is in `p` and the figure's "n.s." in `p_values`.
- **Not recorded:** Fig. S1A (the protocol schematic, whose day numbers duplicate the Methods), Fig. S1C and
  Fig. 4B (representative images, no values), Fig. S2A (overcrowding at higher EC densities — stated only as
  an observation with no measure). The EC50s are fitted curve parameters the paper prints as results, so I
  kept them as an item rather than treating them as model output.
- **Durations not computed.** `wnt_activation_days` and `wnt_inhibition_days` are *not stated*: the Methods
  give the day each medium changed, not a duration, and the spec forbids computing a context value.
- **Supplement files.** `mmc1.sml` and `mmc2.sml` are GIF images of Figs S1 and S2 (the ".sml" extension is the
  publisher's). No text can be extracted from them, so values in them are anchored to their unit.

## Figures and data reader

- **F2C (Fig. 2C, main.pdf p. 3), raster, bar only.** The figure is one embedded image (~300 dpi). Panel C plots
  individual wells with mean ± SD bars, but in every group the markers overlap one another and lie under the black
  mean line, whiskers and caps (the purple Dox + TZM diamonds included), so they do not each stand alone and are not
  counted (`countable: false`, no points). Read: mean line and upper SD cap per group, axis calibrated from the four
  y tick marks (labels 1.5/1.0/0.5/0.0 assigned top to bottom; tick labels are raster). No n or P check is possible;
  the legend gives no n ("at least 3 biological replicates per condition" in Methods; the marker clusters look like
  roughly 7–20 per group, a judgement by eye and not recorded).
- **Readings against printed text.** Dox 0.996 (normalized to 1 by definition); Dox + NRG-1 0.440 (printed −56 ± 14%;
  read SD 0.134); Dox + NRG-1 + TZM 0.640 (printed −36 ± 12%; read SD 0.123); Dox + TZM 1.065 (printed +6.8 ± 21.4%;
  read SD 0.214). The printed "58 ± 38% increase" of Dox + NRG-1 + TZM over Dox + NRG-1 does not follow from the
  plotted means (0.640/0.440 = +45%); it may be a mean of per-experiment ratios. Not corrected; noted only.
- **Labels.** Each plotted group is linked once per item that compares it (8 labels, 4 distinct readings), because a
  figures.yaml label links one item.
- **No data files.** `mmc1.sml` and `mmc2.sml` are GIF images (Figs S1, S2), not tables; no `data.yaml` rows.
- **F3B (Fig. 3B, main.pdf p. 4), raster, bar only.** Panel B of the Fig. 3 JPEG plots individual wells with
  mean ± SD bars. In every group the markers overlap one another and lie under the mean line and whiskers (the blue
  Dox circles most), so none are counted (`countable: false`, no points; no n check). Axis calibrated from the five
  raster y tick marks (labels 2.0/1.5/1.0/0.5/0.0 assigned top to bottom); x order from the +/- table (Dox; Dox +
  HB-EGF; Dox + HB-EGF + TZM; Dox + TZM). Read means (upper SD end): Dox 1.000 (1.127); Dox + HB-EGF 0.735 (0.929);
  Dox + HB-EGF + TZM 0.921 (1.156); Dox + TZM 0.931 (1.115). These agree with the printed −26 ± 19% and −7.8 ± 23%
  (read SD 0.194 and 0.235). The printed "+27 ± 24%" of Dox + HB-EGF + TZM over Dox + HB-EGF is +25% from the plotted
  means (0.921/0.735); close, possibly a mean of per-experiment ratios. Not corrected. 8 labels link 4 readings.
- **F3C (Fig. 3C, main.pdf p. 4), raster, bar only.** Panel C of the Fig. 3 JPEG plots individual wells (squares,
  triangles) with mean ± SD bars. The markers overlap in stacks and lie under the mean line and whiskers in every
  group, so none are counted (`countable: false`, no points; no n check; Methods give only "at least 3 biological
  replicates per condition"). Axis calibrated from the four raster y tick marks (labels 1.5/1.0/0.5/0.0 assigned top
  to bottom); x order from the +/- table (NRG-1 +/−/+, HB-EGF −/+/+: Dox + NRG-1; Dox + HB-EGF; Dox + NRG-1 +
  HB-EGF). Bars are searched only below the lowest significance bracket. Read means (upper SD end): Dox + NRG-1 0.438
  (0.576); Dox + HB-EGF 0.737 (0.932); Dox + NRG-1 + HB-EGF 0.369 (0.417). These agree with the printed −56 ± 14% and
  −63 ± 5% (read SD 0.138 and 0.048). The HB-EGF group is linked to both F3C_nrg_vs_hb and F3C_both_vs_hb (4 labels,
  3 readings). F3C_both_vs_nrg has printed values and was not linked to the figure.
- **F4C (Fig. 4C, main.pdf p. 5), raster, bar only.** Panel C of the Fig. 4 JPEG (crop 285.0–397.5 × 56.6–236.0 pt)
  plots individual wells with mean ± SD bars. Blue (+Dox) and red (+Dox +TZM) markers overlap and lie under the mean
  line and whiskers; the green triangles (+Dox +NRG-1, about 7 visible) partly hide behind the lower cap and could hide
  under the mean line. So no group's points stand alone (`countable: false`, no points; no n check against "at least
  3 biological replicates"). Axis calibrated from the four raster y tick marks (1.5/1.0/0.5/0.0 top to bottom); x order
  as labelled (+Dox; +Dox +TZM; +Dox +NRG-1). Read means (upper SD end): +Dox 1.000 (1.109); +Dox +TZM 1.101 (1.219);
  +Dox +NRG-1 1.035 (1.109). The TZM change (+10%, read SD 0.118) agrees with the printed 10 ± 12%. The +Dox group is
  linked to both F4C_tzm_vs_dox and F4C_nrg_vs_dox (4 labels, 3 readings).
- **S2 (Fig. S2B, mmc2.sml), raster, bar only.** The paper folder's two supplement files, mmc1.sml and mmc2.sml,
  are not supplement documents: they are small GIF thumbnails (219 x 159 px: Fig. S1; 219 x 141 px: Fig. S2). No
  full-resolution Fig. S2 and no supplementary text are present. Panel B was read from the thumbnail at its native
  96 dpi (crop 105.0–164.25 × 0–105.75 pt of the GIF opened as a page). It plots individual wells (blue circles
  +Dox, about 10 visible; red squares +Dox +TZM, about 6 visible) with mean ± SD bars, but in both groups markers
  touch one another and lie under the mean line, whiskers and caps, so none are counted (`countable: false`, no
  points; no n check against "at least 3 biological replicates per condition"). Axis from the four y ticks (1.5/1.0/
  0.5/0.0 top to bottom); x order as labelled (+Dox; +Dox +TZM). Read means (upper SD end): +Dox 1.001 (1.101);
  +Dox +TZM 0.899 (1.069). Intervals are ±0.6 native px plus calibration misfit (about ±0.010); at thumbnail
  resolution this may understate the blur of 2-px lines. The +Dox mean near 1.0 agrees with the stated
  normalization to the Dox group. S2_tzm_vs_dox stays "cannot check": with no points, its Tukey P cannot be rechecked.

## Vocabulary agent

- **number_of_lines 'single'** flagged *not a context* (no better flag kind fits a number written as a word that code does not parse). The paper says "we utilized a single iPSC line"; the reader should write `1`.
- **HB-EGF**: no ChEBI entry for the protein (lookup gave only CHEBI:80178 *Heparin binding peptide*), so added as own term `treatment:hb_egf` (root, sibling of `treatment:egf` and `treatment:nrg1`), synonym "HB-EGF".
- **ECFC-EC**: mapped to CL:0009090 *endothelial colony forming cell* (ECFC-derived endothelial cells; CL has no separate class for the outgrowth ECs). Adopted for `cell_types` too and given the synonym "ECFC-EC", so "ECFC-EC" and "iPS-CM + ECFC-EC" now match by code.
- **LDH release** mapped to the existing `measure:released_protein_level` with `protein: LDH`, not a new term (rule 4: a qualifier is enough). "relative LDH release" leaves `expressed_as`/`normalised_to` out because it is not normalised the same way everywhere (F1 states a % change against the untreated control; the dose-response curves in F2A/F3A do not say). "normalized LDH release" is `expressed_as: normalised`, `normalised_to` the doxorubicin group after the control is subtracted, as the paper defines it.
- **NRG-1 in the growth medium** (ELISA, pg/ml) mapped to `measure:secreted_protein_level` (protein NRG-1), not `spent_medium_concentration`: the paper frames it as secretion by ECFC-ECs. That term's dimension is *amount*, but the value is a mass concentration. A later re-map may need to move it.
- **platform 'monolayer co-culture in 96-well plates'**: mapped to `platform:monolayer` with `format: 96-well plates`. "co-culture" is sent as a split request to `endothelial_cell`, which already holds ECFC-EC, so there is no contradiction. Other units use "96-well plate" and map to the broader `platform:culture_2d`.
- **EC50**: `measure:ec50` with `compound: doxorubicin` and `response: relative LDH release`.
- No new measure terms, so no standing keys were written.
- Possible record issue: F4A group `ipsc` lists `transgene: GCaMP6f` for undifferentiated iPSCs. That may be right for a GCaMP6f WTC-11 line, but it should be checked.

## Formula agent

- **% changes in normalized LDH release** (F2C, F3B, F4C) are mapped to `relative_decrease` / `relative_change` against the doxorubicin group, with both groups' means taken from the figure readings. The paper does not say how it built them (ratio of group means or something else), so `aggregation: not stated`.
- **F3C decreases (56 %, 63 %)**: the doxorubicin group is not plotted in Fig. 3C. I used `relative_decrease_from_ratio` (s = 1 − n), because the stated normalisation makes the doxorubicin mean 1. F3C prints the same 56 ± 14 % as Fig. 2C, which suggests it was copied from that experiment rather than taken from Fig. 3C's own data. The reading agrees anyway.
- **Observation for code:** F2C_tzm_vs_nrg prints 58 %, but the readings give 0.640/0.440 − 1 = 45.5 %. F3B_tzm_vs_hb prints 27 %, but the readings give 25.3 %. I found no simple formula from the printed decreases that yields either number: (56 − 36)/36 = 56 %, and (26 − 7.8)/74 = 25 %. Possibly a mean of per-sample ratios with paired wells, but that is not stated.
- **The normalisation formula** (Ameasured − Acontrol)/(ADOX − Acontrol) is written once per unit (F2C, F3B, F3C, F4C, S2) under `ratio_of_differences`. It has no output: no absorbances are printed, so it cannot be rebuilt. The spec does not say whether a printed formula with no checkable output should be one entry per item or one per unit.
- **F1 relative LDH** ("relative to the average of the no-drug control") feeds the 5.4 % decrease. Its inputs are not stated because Fig. 1 has no readings.
- **EC50 (F2A)**: no formula. It is a GraphPad dose-response fit and the model is not stated.
- **qPCR (F4A)**: "comparative Ct method" is a named operation, mapped to `fold_change_from_ct`. Neither efficiency assumption is reported. No values are printed, so there is no output.
- No proposals: every step was covered by an existing entry.
