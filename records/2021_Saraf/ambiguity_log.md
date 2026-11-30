## Record reader

- **Two differentiation protocols in one group.** Every unit except the RNA-seq panels uses cells from both SCVI 273
  (CHIR99021 then IWR) and IMR-90 (Activin A then BMP4), so one group's `differentiation_factors` is two stated
  protocols. No single sentence names all four molecules, so the combined value "Activin A + BMP4 + CHIR99021 + IWR"
  carries its own `anchor` (the IMR-90 sentence) plus a `note` naming the SCVI sentence, rather than a
  `context_anchors` entry whose quote holds every word. The RNA-seq units (SCVI 273 only) carry "CHIR99021 + IWR" the
  same way. The schema has no way to state one field's value per cell line inside a group.
- **Treatment day as `time_point`.** ROS (Fig. 1b) and caspase 3/7 (Fig. 1d) were measured on days 1–4 of TNF-α
  treatment, which are not culture days, so each day is a group with `time_point: day N` crossed with dose (20 groups
  per unit). "day 1" is printed only as a figure panel title, so its anchor is `kind: unit`. `day_of_measurement` is
  *not stated* throughout: the supplementary timeline shows treatment from day 18–20 to day 22–24, but no sentence
  gives a culture day for any measurement, and computing one was not allowed.
- **Significance marks without a stated test or threshold (Fig. 4d).** The spark panels print *, **, *** and ****, but
  the Fig. 4 legend's thresholds and test ("two-way ANOVA with post-hoc analysis with Chi-square *p < 0.05, **p < 0.01")
  are worded for panel (a) only, and *** and **** are not defined anywhere for this figure. Every Fig. 4d item is
  therefore `test: not stated` and `p: significant, threshold not stated`.
- **Fig. 1d asterisks under a bare one-way ANOVA.** The legend names only "one-way ANOVA" yet marks individual bars; I
  recorded the test as printed and read each bar's mark as a pairwise result against the untreated control.
- **Figure-only numbers.** The stacked-bar labels (Fig. 4a, Fig. 5b), the pie percentages and N (Fig. 4b), the waves
  percentages (Fig. 4d) and the supplementary purity table (Fig. S1c) are text inside images that neither extractor
  returns; their items are anchored with `kind: unit`. Values printed both in the text and in a figure are written
  twice with `_text` and `_fig` suffixes.
- **Arrhythmia subtypes not assigned (Fig. 4b).** Each pie splits the abnormal cells into Type A/B/C/T by colour only,
  and the slice labels cannot be tied to a subtype with confidence from the rendered figure, so only the normal-beating
  percentage and N per group are recorded, with a note.
- **Down-regulated genes printed without a sign.** Fig. 4e's text gives e.g. "ATP2A2 (0.62 log2 fold)" for genes it
  calls down-regulated. The values are recorded as printed with a `suspected_error`, because code would otherwise read
  them as increases.
- **`number_of_lines` left *not stated*.** The paper names two lines but prints no count, and counting them would be a
  computed value. Code can count the mapped `cell_line` terms.
- **Benchmark/other-study groups: none.** The paper compares only its own engineered groups; rodent and primary-cell
  findings appear as attributed claims, not as groups.
- **`mechanical_load: not applicable`** for a 2D monolayer in a well plate — the paper states no load, and "static"
  would be my word, not theirs.
- **Supplementary videos S1–S5** are named for the Ca2+ propagation of Fig. 5 but are not in the folder; listed under
  `source.missing`. The RNA-Seq data are promised to GEO with no accession, also listed as missing.
- **Model outputs:** none (no simulations or fitted models in this paper).

## Figures and data reader

**F1b (Fig. 1b, relative ROS level, days 2–4).** No released data or table gives these values (the .docx holds
Supplementary Figs. S1–S2 and legends, no tables); read from the journal PDF p. 4, a raster image (~300 dpi native), by `figures/F1b.py`.
Day 1 is not read (no item uses it). Each control group is returned once per item that compares with it.
- Axes calibrated from the tick stubs found in the image against the printed tick labels (5 per panel, exact fit).
- Markers separated from bar outlines, error bars and asterisks by a morphological opening (disk radius 4 px). A group
  gives points only when every marker stands alone: no opened blob larger than 1.3× one symbol (merged symbols, or a
  symbol fused into the bar's top stroke or a cap) and no two symbols touching once regrown 5 px into the image.
- Points read for **d2_c0 (5), d2_c100 (5), d4_c10 (4)**; printed n = 4–5, so all counts fit. Point means agree with the
  read bar means within the bar interval (2402 vs 2330; 4693 vs 4629; 8315 vs 8299). Only ROS_d2_c100 has points on both sides.
- Not countable (bar only): d2_c1 (squares merged on the bar top), d2_c10 (a triangle sunk into the bar top stroke),
  d2_c20 (triangles stacked on the cap), d3 all five groups and d4_c0, c1, c20, c100 (touching or merged symbols).
  These are judgements of a fixed rule; a looser rule (ignoring symbols fused with a stroke) would count more groups.
- Bar means read as the centre of the bar's top stroke, error as the upper cap centre; interval widened by 2.5 px
  (half the ~5 px stroke) because stroke centre vs outer edge is not known. The error is kept only when the upper and
  lower caps are symmetric about the mean (within 3 px); found for d2_c20, d3_c0, d3_c1 only. d3_c10 has no bar
  reading (its top stroke is covered by markers).
- Triangle symbols (10 and 20 ng/mL): the opened blob loses its tips, so its box centre can sit up to ~R px off the
  symbol centre; their point intervals are widened by 4 px. Whether GraphPad centres a triangle on its box or its
  centroid is not known.

**F1d (Fig. 1d, caspase 3/7 activity, days 2–4).** No released data or table gives these values; read from the
journal PDF p. 4 (raster, ~300 dpi native) by `figures/F1d.py`, using the same rules as F1b. Day 1 is not read (no item
uses it). The Fig. 1c images have no numbers to read.
- Axes calibrated from the 6 tick stubs per panel against the printed labels (0–5000 for day 2, 0–10000 for days 3 and 4).
- **No group is countable.** Every group has 9–10 markers (printed n = 9–10) packed into a ~60 px bar. In every group
  at least one opened blob is two or more merged symbols, or one is fused with the bar top or error bar, or two symbols
  touch. The groups that come closest are d3_c100 and d4_c100 (9 separate blobs each, one touching pair each) and
  d2_c100 (10 blobs, several touching). So no points were stored, and no point-based check is possible for CASP items.
  A looser rule would count some of the 100 ng/mL groups. That is a design choice I did not make.
- Bar means read for all 13 groups as the topmost dark band spanning the whole bar between its side strokes. d4_c10
  and d4_c20 read the same mean (4700): both top strokes are on the same pixel rows. SEM caps that are symmetric
  within 3 px were found only for d2_c100 and d4_c0. Elsewhere the caps are hidden by markers.
- Symbol size per dose is the 25th percentile of opened blob sizes over days 2–4 (F1b used the median), because most
  blobs here are merged symbols.

### F2 (Fig. 2b, raster, journal_version.pdf p. 5)
- No table, supplement or released data holds these values (the supplement .docx has figure legends only). Fig. 2a is
  images. Read: Viability and Dead cells panels, groups the items compare (Viability c0, c100; Dead c0, c20, c100).
- Countable: Viability 0 ng/mL only, 4 circles (printed n = 4–6). Their mean is 7956; the bar mean reads 7971. Their SEM
  is ≈600; the drawn SEM is 585.
- Not countable (bar only): Viability 100 ng/mL (5 diamonds; one is fused with the lower SEM cap, and the middle top
  one touches the whisker); Dead 0 ng/mL (5 circles; two sit on the bar top and two touch the lower cap); Dead
  20 ng/mL (4 down triangles; one sits on the bar top and one touches the upper cap); Dead 100 ng/mL (5 diamonds; one
  sits on the upper cap and one on the bar top). The marker counts are by eye and are not results.
- Mean is taken at the upper edge of the bar's top stroke, not its centre. In all four bars where both caps are found,
  the caps' midpoint lies on that edge (the stroke is drawn inside the bar outline). SEM caps were found for Viability
  c0 and c100, and Dead c20 and c100. Dead c0's upper cap is fused with circles.
- An opened blob smaller than half a marker (whisker meeting the bar top) is treated as a stroke junction, not a marker.

### F7a (Fig. 7a and 7b)
- Not read; recorded as `no_points`. Fig. 7a is a blurred, upsampled raster dot plot (beat rate, contraction velocity
  and relaxation velocity; n = 30–70). In every group the markers merge into solid horizontal bands (beat rates fall on
  a few discrete values), so no group is countable. Mean lines show only for some groups (e.g. beat rate c1 and c20;
  contraction c1, c20 and c100; relaxation c100); the rest are hidden under markers, and no SEM bar shows for any
  group. The author manuscript (nihms p. 25) has the same image at lower resolution. Fig. 7b is representative
  traces with no group values.
- Supplement .docx has no tables and no contractility values; no data file covers BEAT, CONTR or RELAX items.
- Judgement: reading only the mean lines we can see was rejected. Means read from a bar are not checked (02-audit,
  *Reading figures*), and half the groups would have none.

## Vocabulary agent

- **TNF-α (treatment)**: the pinned ChEBI holds only *Recombinant Tumor Necrosis Factor-alpha (human)* (CHEBI:197440) and a zebrafish recombinant. The paper never says its TNF-α was recombinant or human, so I added the own term `treatment:tnf_alpha` (adopt_own) rather than adopt CHEBI:197440. If a later re-read finds the supplier line, it could move to CHEBI:197440.
- **"IWR" (differentiation_factors)**: printed with no number ("10 mM IWR"). IWR-1 (own) and IWR2 (own) both exist, so "IWR" is broader than either. I added `differentiation_factors:iwr_not_specified` with the synonym "IWR" and did not guess IWR-1.
- **"cardiospheres" (purification)**: described only by citation (Nguyen et al., 2014). Added `purification:cardiosphere_enrichment` under suspension culture enrichment, not under dissociation and reaggregation, because this paper does not describe the method.
- **"RPMI + B27" (cm_medium)**: mapped to RPMI 1640. Split request: B27 → supplements (it already says "B27 with insulin", which agrees).
- **Flags (several measures)**, for the record reader:
  - "proportion of cardiomyocytes with normal or abnormal intracellular Ca2+ transients": the normal and abnormal shares are in one item.
  - "proportion of cells beating synchronously or non-synchronously": both shares, including the chi-square items PROP_chi_*.
  - "localization of pan-cadherin and connexin-43 to the plasma membrane": two proteins in one item.
- **Synchrony is calcium, not motion**: "proportion of cells beating synchronously/asynchronously" comes from Fluo-4 imaging (Methods 2.8, Ca2+ propagation). The new terms sit under *synchrony of calcium transients*, not *beating synchrony*, even though the paper says "beating".
- **"relative ROS level"**: the legend calls it mean fluorescence intensity of DCFDA, which is absolute rather than relative. I left `expressed_as` to the values. Probe written as "DCFDA" (legend); Methods say carboxy-H2DCFDA.
- **Gene sets mapped, not flagged**: gap junction genes (GJA5, GJB1, GJB2, GJD2), the cadherin family, and contractile and aerobic-respiration genes went to *expression of a gene set*. The gap-junction item could instead be four single-gene items; the spec does not say which is right.
- **GO items**: mapped to *functional enrichment p-value* with the GO term as `annotation`. The up/down gene set was not added as `gene_set`, because only the stated direction gives it.
- **Key choices**: the value keys of the new abnormal/normal and synchronous/asynchronous cell-fraction measures require `method`, because a waveform-classification criterion surely changes the shares. The spec only says "where known to differ", so this was a judgement.

## Formula agent

- **Stacked-bar complements as stated formulas.** The Fig. 4a and Fig. 5b legends ("Proportion of cardiomyocytes with normal or abnormal…", "as a proportion of synchronous and asynchronous cells") are read as naming a split of each group's cells into two exclusive classes, so each bar's second share is written as `1 - first` (`complement_fraction`). The paper never writes that equation; the legend words are the anchor. Code finds every bar consistent at printed precision, including the record's 73 + 28 (c0, Fig. 4a), 87 + 12 (c0, Fig. 5b) and 44 + 55 (c20, Fig. 5b): integer rounding of two shares can give a sum of 99 or 101.
- **Text asynchrony against figure synchrony.** `PROP_async_text` c10/c20/c100 take their complement from the Fig. 5b synchronous share (the text prints asynchrony only). This mixes a text value with a figure value of the same group; the c20 text value 56 fits 100 − 44, and the figure value 55 sits beside it.
- **Input `kind` for a group proportion.** A share of one group's cells is neither one constant nor one value per sample. I wrote `per sample` so the cell n carries along the chain; the spec does not cover group-level summary inputs.
- **Counts behind the percentages not recorded.** Every percentage (Fig. 4a, 4b, 4d waves, 5b, S1c) is a count over a total, but no count is printed, and N per group (41, 31, 41, 51, 40) is printed only as figure text, which the gate cannot find for a `printed` input. So no `k/N` derivation was written. Observation for code: with N = 41, no integer count gives 28 % (11/41 = 26.8 %, 12/41 = 29.3 %), 60 % or 40 % (Fig. 4a c0, c10); with N = 31, none gives 70 % (Fig. 4b c1). If code checked integer counts against N, these would be found. Fig. 4b "normal" (78 % at c0) and Fig. 4a "normal" (73 % at c0) share N but differ, so they appear to be two classifications.
- **log2 fold changes.** These are written as `l = log(r)/log(2)` (`fold_change_from_log2_fold_change`), with `r` not stated and an alternative noting that DESeq2's log2 fold change is a fitted coefficient, not log2 of a ratio of means. They cannot be checked. The record already flags the down-regulated genes printed without a minus sign.
- **ΔF/F0 not derived.** Ca2+ transient and spark amplitudes are stated as ΔF/F0 with ΔF = F − F0, but no amplitude value is printed or read (Fig. 4d has no readings). With no output, there is no derivation.
- **"Relative" ROS and caspase.** Both are presented as raw mean fluorescence intensity (thousands of a.u. in the readings). There is no normalisation step, so no derivation.
- **No models used**, so there are no assumption reports and no proposals. Bounds: `fraction_bounds` is applied to all 44 percent values.
