## Record reader

- **Figure 2a's protocol labels are image text.** `differentiation_factors: "activin A + BMP4 + bFGF"` cannot be anchored in one sentence of running text (the three factors are introduced across more than 30 words of Methods). I anchored the value to the schematic's own label text with `kind: unit` (Fig. 2a), as the spec allows for values inside an image. If context anchors must come from extractable text only, this value would have to be split across fields or dropped.

- **Every table is a unit, but Table 1 measures nothing.** Table 1 lists RT-PCR primer sequences and amplicon sizes. I wrote it as unit `T1` with no groups and no evidence items, and a note; the alternative readings (a unit with a fabricated item per gene, or no unit at all) both seemed worse. Code may not expect a unit with an empty `groups`.

- **Gel rows as evidence items.** Fig. 3a and 3b are RT-PCR gels: presence/absence bands with no numbers and no test. I recorded one measurement item per gene row (groups = every lane), plus separate directional items where the text asserts a change (Oct4/Nanog/Sox2 down, TBX5/Nkx2.5 up). This inflates the item count; the alternative (one item per panel) would lose the per-gene finding.

- **"One-way ANOVA or Student's t test".** The Methods name two tests without saying which applies where, and no panel names its test. I wrote the whole phrase into `stats.test` rather than choosing one.

- **Two P marks for one comparison.** Fig. 6b''' prints "*P < 0.05" in the legend while the Results sentence prints "(P < 0.05)"; I put the sentence's P in `p` and the legend's in `p_values`. For Fig. 7 the legend distinguishes `*` (Iso vs contr) from `#` (CCh vs contr), so each item carries its own marked P as printed.

- **"over 80%" and "about 20%" in the Discussion.** These restate the Results' 82.4 ± 5.6, 83.6 ± 6.3 and 23.2 ± 2.4 %. I recorded them as second values with a `_discussion` suffix on the same items. "over 80" is a bound, not a mean, so the reported-twice check may read it as a disagreement; the value kind `mean` was the closest fit.

- **α-actin vs α-actinin.** Results (Fig. 4d–f) and the Discussion say "α-actinin"; the Methods, the figure legends and Table 1 say sarcomeric α-actin, and no anti-α-actinin antibody is listed. Recorded as a `suspected_error` on `F4_striation` and noted on the two claims; not corrected.

- **One percentage, two bars.** The text prints a single percentage for "sarcomeric α-actin and cTnT" while Fig. 5d plots a separate bar for each. I kept one item with both markers in its measure and a note; the two bars' values are left for the figures reader.

- **Washout groups.** Fig. 6b/c print Contr, drug and Wash out bars. I made washout its own group (treatment `none`, `time_point` "after washout of Iso"/"of CCh") and wrote the reversibility statements as pairs (wash vs drug) carrying only a `stated_direction`, since no P is printed for them.

- **Contr appears twice.** Fig. 6b''' and 6c''' each plot their own Contr bar; I kept F6b and F6c as separate units with their own `contr` group rather than sharing one control group across both.

- **Benchmark heart group.** "Human heart tissue" RNA appears as a lane in Fig. 3a and 3b. Written as `kind: native tissue` with only species, platform, preparation and donor age; the paper states nothing else about it (age, region, number of donors).

- **Fields with no stated value.** `number_of_lines`, `purity`, `purity_method`, `purification`, `genotype`, `disease_model`, `donor_age`, `culture_calcium_mM`, `incubator_atmosphere` (for cardiomyocyte culture) are *not stated*. In particular I did not use the day-30 marker percentages to fill `purity`: they are the paper's measurement, not a stated context. Wnt days and `cm_day_at_formation` are *not applicable* (an activin A/BMP4 protocol in 2D monolayer).

- **Temperature of the Ca2+ measurement.** Indo-1 loading is stated at room temperature, but the temperature during recording is not stated; I left `temperature: not stated` for F7 rather than carrying the loading temperature over.

## Vocabulary agent

- **time_point words** ("in the presence of Iso/CCh", "after washout of Iso/CCh"): `time_point` is a quantity whose only state is *baseline*, so these are flagged *not a context*. The "presence" wording repeats `treatment`; the washout phase has no home. A declared state such as *washout* (a person's edit to field.yaml) would let code match it.
- **seeding_density "low density"** (F5): flagged *not a context* because it is a quantity with no number. The spec has no flag kind for a qualitative word in a quantity field; *not a context* was the closest.
- **"differentiated cells"** covers samples from days 0–14 (F2, F3b) and the day-30 product (F3a, F4, F5). Mapped to `cell_types:differentiating_ipsc` without a synonym, since the words are broader than that term.
- **"GFP-positive cells" and "appearance of iPSC colonies"** each carry a day as their value, so both map to a new time measure, `measure:reprogramming_milestone_time`, with the feature as a qualifier. The paper does not say what the nGFP reporter was (presumably the kit's transfection control), and the record's `transgene` does not list it.
- **"cells positive for sarcomeric α-actin and cTnT"**: the text prints one percentage for two markers and does not say whether it counts double-positive cells or cells positive for either. Fig. 5d plots one bar per marker. Mapped as one marker-positive value with marker "sarcomeric α-actin and cTnT".
- **Gene names as printed** (ANF, α-MHC, MLC-2a, MLC-2v, sarcomeric α-actin) are kept as the `gene` qualifier, so they will not match the HGNC symbols (NPPA, MYH6, MYL7, MYL2, ACTC1) that other papers may use.
- **"Ca2+ transient decay rate"** (IonWizard) is mapped to decay velocity. The paper does not say whether it is a slope or 1/τ.
- **cell_line**: the unnamed UC-MSC-derived iPSC line has no Cellosaurus entry (searched 'UC-MSC' and 'umbilical'). Added `cell_line:wu_ucmsc_ipsc` through adopt_own, with no synonym, because the words would name any such line.
- **B27 complete supplement** is mapped to B27 with `formulation: complete` instead of a synonym.

## Formula agent

- **Percent positive as `ratio_def`.** "x% of the cells were positive … among the total population" is a named operation (positive / total), mapped to `ratio_def` with both counts *not stated*, per field. The Methods say five fields per mm² were counted and "the differentiation efficacy was then calculated", but not whether the printed mean is the mean of per-field percentages or pooled counts, so `aggregation: not stated`. Nothing can be rebuilt: no counts are printed and Fig. 5d has no points.
- **"α-actin and cTnT" as one percentage.** I kept it as one ratio, as the record does. Whether a cell counted needed both markers or either one is not stated (noted on the derivation).
- **Indo-1 ratio.** "After the subtraction of background fluorescence, the ratio … at 405 and 485 nm" maps to `ratio_of_differences` (R = (F405 − B405)/(F485 − B485)). I keyed it on `F7_spont` and gave it no output, because no value of R is printed. The spec does not say whether a signal-level derivation with no printed output is wanted.
- **Transient parameters and AP frequency.** Amplitude, upstroke Vmax, decay rate and frequency (Fig. 7), and AP frequency (Fig. 6, by citation to Zhang et al. 2009), are all derived quantities whose formulas are not stated. I wrote each as `no_formula` so they land on the completeness list. The washout items (F6b_wash, F6c_wash) got none, since they only restate a direction.
- **Bounds.** `fraction_bounds` applied to the three printed means. Not applied to the Discussion's "over 80" / "about 20" (not numbers) or to the SEMs.
- **Observation for code, not the record:** the "reported twice" check reads "over 80" as inconsistent with 82.4 (and "about 20" with 23.2). These are a bound and an approximation, not a disagreement. The record reader already raised this.
